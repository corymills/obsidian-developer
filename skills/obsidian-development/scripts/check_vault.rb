#!/usr/bin/env ruby
# Read-only consistency checks for Obsidian Developer vaults.
require 'yaml'
require 'date'
require 'pathname'

abort 'Usage: ruby check_vault.rb /absolute/path/to/vault' unless ARGV.length == 1 && Pathname.new(ARGV[0]).absolute?
root = File.realpath(ARGV[0]) rescue abort('Vault does not exist')
abort 'Vault is not a directory' unless File.directory?(root)
issues = []
notes = {}
Dir.glob(File.join(root, '**', '*.md')).sort.each do |path|
  rel = Pathname.new(path).relative_path_from(Pathname.new(root)).to_s
  begin
    text = File.read(path, encoding: 'UTF-8')
    match = text.match(/\A---\s*\r?\n(.*?)\r?\n---\s*(?:\r?\n|\z)/m)
    next unless match
    data = YAML.safe_load(match[1], permitted_classes: [Date, Time], aliases: false)
    next unless data.is_a?(Hash)
    notes[rel.sub(/\.md\z/, '')] = [data, text[match.end(0)..-1]]
  rescue StandardError => e
    issues << "#{rel}: invalid frontmatter (#{e.message})"
  end
end

def resolve_link(value, notes)
  return nil unless value.is_a?(String) && value.match?(/\A\[\[[^\]]+\]\]\z/)
  target = value[2..-3].split('|', 2)[0].split('#', 2)[0].sub(/\.md\z/, '')
  return target if notes.key?(target)
  matches = notes.keys.select { |key| File.basename(key) == target }
  matches.length == 1 ? matches[0] : nil
end

statuses = ['Ready to start', 'In progress', 'Validation', 'Done', 'Blocked']
tasks = notes.select { |_path, (data, _body)| data['type'] == 'task' }
requests = notes.select { |_path, (data, _body)| data['type'] == 'refinement' }
ids = Hash.new { |h, k| h[k] = [] }
requests.each { |path, (d, _)| d['request_id'].to_s.empty? ? issues << "#{path}: missing request_id" : ids[d['request_id']] << path }
ids.each { |id, paths| issues << "Duplicate request_id #{id}: #{paths.join(', ')}" if paths.length > 1 }
board = File.join(root, 'Board.md')
entries = Hash.new { |h, k| h[k] = [] }
if File.file?(board)
  column = nil
  File.foreach(board) do |line|
    if (heading = line.match(/^##\s+(.+?)\s*$/))
      column = statuses.include?(heading[1]) ? heading[1] : nil
    elsif column && (entry = line.match(/^\s*-\s*\[[ xX]\]\s*(\[\[[^\]]+\]\])/))
      target = resolve_link(entry[1], notes)
      if target && tasks.key?(target)
        entries[target] << column
      else
        issues << "Board: unresolved or non-task link #{entry[1]}"
      end
    end
  end
else
  issues << 'Board.md is missing'
end
issues << 'Project.md is missing' unless File.file?(File.join(root, 'Project.md'))
tasks.each do |path, (d, body)|
  status = d['status']
  kind = d['task_kind']
  issues << "#{path}: invalid task_kind #{kind.inspect}" if !kind.nil? && !['implementation', 'spike'].include?(kind)
  issues << "#{path}: invalid status #{status.inspect}" unless statuses.include?(status)
  issues << "#{path}: board_column does not match status" unless d['board_column'] == status
  issues << "#{path}: expected one board entry, found #{entries[path].length}" unless entries[path].length == 1
  issues << "#{path}: board column does not match status" if entries[path].length == 1 && entries[path][0] != status
  request = resolve_link(d['request'], notes)
  if !request || !requests.key?(request)
    issues << "#{path}: missing or unresolved request link"
  else
    rd = requests[request][0]
    issues << "#{path}: request_id does not match refinement" if d['request_id'].to_s.empty? || d['request_id'] != rd['request_id']
    %w[issue_key issue_url].each { |key| issues << "#{path}: #{key} does not match refinement" if d[key] != rd[key] }
  end
  if !d['dependencies'].is_a?(Array)
    issues << "#{path}: dependencies must be a list"
  else
    d['dependencies'].each do |link|
      dep = resolve_link(link, notes)
      if !dep || !tasks.key?(dep)
        issues << "#{path}: unresolved or non-task dependency #{link.inspect}"
      elsif dep == path
        issues << "#{path}: task depends on itself"
      elsif ['In progress', 'Validation', 'Done'].include?(status) && tasks[dep][0]['status'] != 'Done'
        issues << "#{path}: active or completed task has unfinished dependency #{dep}"
      end
    end
  end
  if status == 'Blocked' && !statuses[0..2].include?(d['resume_column'])
    issues << "#{path}: blocked task needs a valid resume_column"
  end
  if status == 'Done'
    if kind == 'spike'
      findings = body.to_s.match(/^##\s+Findings and evidence\s*\r?\n(.*?)(?=^##\s|\z)/mi)
      issues << "#{path}: Done spike has no findings and evidence section content" if !findings || findings[1].strip.empty?
    end
    validation = body.to_s.match(/^##\s+Validation\s*\r?\n(.*?)(?=^##\s|\z)/mi)
    issues << "#{path}: Done task has no validation section content" if !validation || validation[1].strip.empty?
  end
end
# Detect cycles in task dependencies, including self-links (reported above).
graph = {}
tasks.each do |path, (data, _)|
  graph[path] = Array(data['dependencies']).map { |link| resolve_link(link, notes) }.select { |dep| dep && tasks.key?(dep) && dep != path }
end
visited = {}
stack = []
reported = {}
visit = lambda do |node|
  visited[node] = :active
  stack << node
  graph[node].each do |dep|
    if visited[dep] == :active
      cycle = stack[stack.index(dep)..-1] + [dep]
      key = cycle[0...-1].sort.join('\0')
      unless reported[key]
        issues << "Dependency cycle: #{cycle.join(' -> ')}"
        reported[key] = true
      end
    elsif !visited[dep]
      visit.call(dep)
    end
  end
  stack.pop
  visited[node] = :done
end
graph.keys.each { |node| visit.call(node) unless visited[node] }

if issues.empty?
  puts "Vault check passed: #{tasks.length} task(s), #{requests.length} request(s)."
else
  puts issues.map { |issue| "- #{issue}" }
  warn "Vault check found #{issues.length} issue(s)."
  exit 1
end
