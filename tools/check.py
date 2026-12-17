#!/usr/bin/env python3
"""Check the Commonshub templates for mistakes Emissary would reject or silently ignore.

The .hjson files are kept as strict JSON (which is valid HJSON), so no packages are needed.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "commonshub"
HANDBOOK = ROOT / "commonshub-handbook"
TOKEN = re.compile(r"^[a-z0-9-]{1,64}$")

problems = []


def check(ok, message):
    if not ok:
        problems.append(message)


def load(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as error:
        sys.exit(f"Cannot read {path.relative_to(ROOT)}: {error}")


theme = load(THEME / "theme.hjson")
handbook = load(HANDBOOK / "template.hjson")

check(handbook.get("shareWithChildren") is True, "The handbook must set shareWithChildren, or its pages stay hidden")
check(handbook.get("templateRole") == "folder", "The handbook's templateRole must be 'folder', or it can't hold articles")
check("outbox" not in handbook["states"]["published"], "The handbook must not be sent to followers")

# Version: the theme's name must match the newest entry in the changelog
version = re.search(r" (v\d+\.\d+)$", theme["label"])
newest = re.search(r"^## (v\d+\.\d+)", (ROOT / "CHANGELOG.md").read_text(encoding="utf-8"), re.MULTILINE)
check(version, "The theme's label must end with a version, such as v0.4")
check(newest, "CHANGELOG.md has no version entry")
if version and newest:
    check(version[1] == newest[1], f"The theme says {version[1]} but the changelog says {newest[1]}")

    head = (THEME / "includes-head.html").read_text(encoding="utf-8")
    check(f"stylesheet?v={version[1][1:]}" in head, f"includes-head.html must load the stylesheet with ?v={version[1][1:]}, or browsers keep the old look")

# Emissary shrinks the HTML before it reads the {{ }} parts, and that damages quotes and
# capital letters inside a tag. {{if $icon}} is safe there; {{if ne "" $icon}} is not.
ACTION = re.compile(r"\{\{.*?\}\}", re.DOTALL)
TAG = re.compile(r"<[a-zA-Z](?:\{\{.*?\}\}|\"(?:\{\{.*?\}\}|[^\"])*\"|'(?:\{\{.*?\}\}|[^'])*'|[^>\"'])*>", re.DOTALL)
for file in sorted(THEME.glob("*.html")) + sorted(ROOT.glob("commonshub-*/*.html")):
    html = re.sub(r"<!--.*?-->", "", file.read_text(encoding="utf-8"), flags=re.DOTALL)
    for action in ACTION.findall(html):
        check("<" not in action, f"{file.name}: {action} has an opening angle bracket, which Emissary takes for an HTML tag")
    for tag in TAG.findall(html):
        for action in ACTION.findall(tag):
            check('"' not in action and "'" not in action, f"{file.name}: move the quotes in {action} out of the HTML tag, or Emissary can't load the theme")
        outside = re.sub(r"\"(?:\{\{.*?\}\}|[^\"])*\"", "", tag, flags=re.DOTALL)
        for action in ACTION.findall(outside):
            check(action == action.lower(), f"{file.name}: {action} sits between attributes, where Emissary makes it lowercase")

# Pages
seen = {}
for page in theme["startupStreams"]:
    token = page.get("token", "")
    check(TOKEN.match(token), f"Bad page token: {token!r}")
    check(token not in seen, f"Page listed twice: {token}")
    parent = page.get("parentToken")
    if parent:
        check(parent in seen, f"{token}: its parent {parent!r} must be listed before it")
        check("anonymous" not in page, f"{token}: a handbook page must not be public")
    if page["templateId"] in ("folder", "commonshub-discover"):
        check(page.get("data.format") in ("CARDS", "TABLE", "COLUMNS"), f"{token}: a folder needs data.format")
    elif page["templateId"] == "commonshub-handbook":
        check("anonymous" not in page, "The handbook must not be public")
        check(page.get("data.format") in ("CARDS", "TABLE", "COLUMNS"), f"{token}: a folder needs data.format, or Emissary stops adding pages")
    else:
        check((THEME / "content" / f"{token}.md").is_file(), f"Missing content/{token}.md")
    seen[token] = page

for file in sorted((THEME / "content").glob("*")):
    check(file.suffix == ".md" and file.stem in seen, f"content/{file.name} isn't used by any page")
    for link in re.findall(r"\]\(/([^)#]*)\)", file.read_text(encoding="utf-8")):
        check(link in seen, f"content/{file.name} links to a page that doesn't exist: /{link}")
        if link in seen and not seen.get(file.stem, {}).get("parentToken"):
            check("anonymous" in seen[link], f"content/{file.name} is public but links to a private page: /{link}")

# Start pages
for who, path in theme["startupDefaultPages"].items():
    if not path.startswith(("/@", "/admin")):
        check(path.lstrip("/") in seen, f"The start page for {who} doesn't exist: {path}")

# Article starters: every other template folder in this repository
for file in sorted(ROOT.glob("commonshub-*/template.hjson")):
    name = file.parent.name
    starter = load(file)
    check(starter.get("templateId") == name, f"{name}: templateId must match the folder's name")
    if starter.get("templateRole") == "folder":
        check(starter.get("extends") == ["folder"], f"{name}: must extend folder")
        continue
    check(starter.get("extends") in (["article-editorjs"], ["commonshub-featured-question"]), f"{name}: must extend article-editorjs or commonshub-featured-question")
    check(starter.get("tagPaths") == ["data.tags"], f"{name}: needs tagPaths, or Emissary ignores its hashtags")
    for step in starter.get("actions", {}).get("create", {}).get("steps", []):
        if step.get("do") == "set-state":
            check(step.get("state") == "default", f"{name}: a new article must start as a draft")
        raw = step.get("values", {}).get("content.raw")
        if raw is not None:
            try:
                blocks = json.loads(raw)["blocks"]
            except (ValueError, KeyError, TypeError):
                check(False, f"{name}: the starter text isn't valid, so the editor would open empty")
            else:
                check(all(b.get("type") in ("header", "paragraph", "list", "image", "quote", "code") for b in blocks), f"{name}: uses a block the editor doesn't have")

# Groups
for group in theme["startupGroups"]:
    check(TOKEN.match(group.get("token", "")), f"Bad group token: {group.get('token')!r}")
    check(0 < len(group.get("label", "")) <= 64, f"Group label is missing or too long: {group}")
    check(len(group.get("description", "")) <= 1024, f"Group description is too long: {group['label']}")

# Checklist
for task in theme["startupTasks"]:
    check(len(task["value"]) <= 32, f"Checklist value is too long: {task['value']}")
check(len(theme["startupTasks"]) <= 16, "Emissary allows at most 16 checklist items")

if problems:
    print("\n".join(f"- {problem}" for problem in problems))
    sys.exit(1)

print(f"All good, {version[1]}: {len(seen)} pages, {len(theme['startupGroups'])} groups, {len(theme['startupTasks'])} checklist steps")
