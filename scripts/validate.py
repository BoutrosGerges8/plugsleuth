import json, pathlib, re, sys

p = json.loads(pathlib.Path(".claude-plugin/plugin.json").read_text())
m = json.loads(pathlib.Path(".claude-plugin/marketplace.json").read_text())
skill = pathlib.Path("skills/plugsleuth/SKILL.md").read_text()
errors = []
if p["name"] != m["plugins"][0]["name"]:
    errors.append("plugin name differs between the two JSON files")
if not re.match(r"---\nname: plugsleuth\ndescription: .+\n---\n", skill):
    errors.append("SKILL.md frontmatter is wrong")
for ref in re.findall(r"references/[\w-]+\.md", skill):
    if not pathlib.Path("skills/plugsleuth", ref).exists():
        errors.append("missing " + ref)
print("\n".join(errors) or "OK")
sys.exit(1 if errors else 0)
