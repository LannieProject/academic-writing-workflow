"""Check the deployable skill package without third-party Python dependencies."""
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\[[^\]\n]+\]\(([^)\s]+)\)")
entrypoint = ROOT / "SKILL.md"
frontmatter = entrypoint.read_text(encoding="utf-8").split("---\n", 2)[1]
ruby = """
require 'yaml'
metadata = YAML.safe_load(STDIN.read)
name = metadata.fetch('name')
description = metadata.fetch('description')
abort 'Invalid name' unless name == ARGV.fetch(0) &&
  name.match?(/\\A[a-z0-9]+(?:-[a-z0-9]+)*\\z/) && name.size <= 64
abort 'Invalid description' unless description.is_a?(String) &&
  (1..1024).include?(description.strip.size)
"""
subprocess.run(["ruby", "-e", ruby, ROOT.name], input=frontmatter, text=True, check=True)

checked = 0
reachable = {entrypoint}
pending = [entrypoint]
graph = {}
for path in ROOT.rglob("*.md"):
    if ".runtime-evidence" in path.relative_to(ROOT).parts:
        continue
    graph[path] = []
    for target in LINK.findall(path.read_text(encoding="utf-8")):
        if "://" in target or target.startswith("#"):
            continue
        destination = (path.parent / target.split("#", 1)[0]).resolve()
        if not destination.is_relative_to(ROOT) or not destination.is_file():
            raise SystemExit(f"Invalid link in {path.relative_to(ROOT)}: {target}")
        graph[path].append(destination)
        checked += 1

while pending:
    for destination in graph.get(pending.pop(), []):
        if destination not in reachable:
            reachable.add(destination)
            pending.append(destination)

resources = {
    resource
    for directory in ("references", "templates")
    for resource in (ROOT / directory).glob("*.md")
}
if missing := resources - reachable:
    raise SystemExit(f"Unrouted resources: {sorted(missing)}")
print(f"PASS: YAML and folder name, {checked} local links, {len(resources)} reachable resources")
