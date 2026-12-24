#!/usr/bin/env python3
"""Compare the tables of the README and docs/ with the source files.

Reads __init__.py, pyproject.toml and locale/ as text. Imports only the
standard library. Exits 1 on a difference.
"""
import ast
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "locale"
SOURCE = (ROOT / "__init__.py").read_text(encoding="utf-8")
TREE = ast.parse(SOURCE)
PAGES = [ROOT / "README.md"] + sorted((ROOT / "docs").glob("*.md"))
errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


def rows(page, first_header):
    """Body rows of the table of `page` whose first header cell is `first_header`."""
    out, inside = [], False
    for line in (ROOT / page).read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if not line.startswith("|"):
            inside = False
        elif cells[0] == first_header:
            inside = True
        elif inside and not set(cells[0]) <= set(":- "):
            out.append(cells)
    check(out, f"{page}: no table starts with {first_header!r}")
    return out


def lines(path):
    text = path.read_text(encoding="utf-8").splitlines()
    return [l.strip() for l in text if l.strip() and not l.startswith("#")]


def expand(template):
    """All sentences of a template with (a|b) alternatives and [optional] parts."""
    def parse(i, closing):
        options, current = [], [""]
        while i < len(template) and template[i] != closing:
            char = template[i]
            if char in "([":
                inner, i = parse(i + 1, ")" if char == "(" else "]")
                if char == "[":
                    inner = inner + [""]
                current = [a + b for a in current for b in inner]
            elif char == "|":
                options += current
                current = [""]
            else:
                current = [a + char for a in current]
            i += 1
        return options + current, i
    return {normal(s) for s in parse(0, None)[0]}


def normal(sentence):
    return " ".join(sentence.lower().split())


def intents_of(lang, sentence):
    return [p.stem for p in sorted((LOCALE / lang).glob("*.intent"))
            if any(normal(sentence) in expand(l) for l in lines(p))]


def quoted(cell):
    return re.findall(r'"([^"]+)"', cell)


def defaults():
    """Settings keys of the source, with the default the source gives them."""
    found = {}
    for node in ast.walk(TREE):
        if (isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Subscript)
                and ast.unparse(node.targets[0].value) == "self.settings"):
            found[node.targets[0].slice.value] = node.value.value
        if (isinstance(node, ast.Subscript) and isinstance(node.ctx, ast.Load)
                and ast.unparse(node.value) == "self.settings"):
            found.setdefault(node.slice.value, None)
        if (isinstance(node, ast.Call) and ast.unparse(node.func) == "self.settings.get"):
            path = ast.unparse(node.args[1]).split("{self.root_dir}/")[1].rstrip("'\"")
            found[node.args[0].value] = path
    return found


# settings table
source = defaults()
table = {r[0].strip("`"): r[1] for r in rows("docs/settings.md", "Key")}
check(set(table) == set(source), f"settings keys differ: {set(table) ^ set(source)}")
for key, value in source.items():
    if value is None:
        shown = "none"
    elif isinstance(value, bool):
        shown = f"`{str(value).lower()}`"
    elif key == "iss_icon":
        shown = f"`{value}` in the skill folder"
    elif isinstance(value, str):
        shown = f'`"{value}"`'
    else:
        shown = f"`{value}`"
    check(table.get(key) == shown, f"default of {key}: page {table.get(key)!r}, source {shown!r}")

# intent table
handlers = {d.args[0].value for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef)
            for d in n.decorator_list
            if isinstance(d, ast.Call) and ast.unparse(d.func) == "intent_handler"}
intent_rows = rows("docs/voice-commands.md", "Intent file")
check({r[0].strip("`") for r in intent_rows} == handlers, "intent table differs from the handlers")
spoken = {d.args[0].value: {c.args[0].value for c in ast.walk(n)
                            if isinstance(c, ast.Call) and ast.unparse(c.func) == "self.speak_dialog"}
          - {"api_unavailable"}
          for n in ast.walk(TREE) if isinstance(n, ast.FunctionDef) for d in n.decorator_list
          if isinstance(d, ast.Call) and ast.unparse(d.func) == "intent_handler"}
for row in intent_rows:
    named = set(re.findall(r"`([^`]+)`", row[2]))
    check(named == spoken.get(row[0].strip("`")), f"dialogs of {row[0]} differ from the handler")
    for dialog in named:
        check((LOCALE / "en-US" / f"{dialog}.dialog").is_file(), f"no dialog {dialog}")

# README sentences and answers
for said, answer in rows("README.md", "You say"):
    allowed = set()
    for sentence in quoted(said):
        intents = intents_of("en-US", sentence)
        check(intents, f"en-US: no intent holds {sentence!r}")
        allowed |= {l for i in intents for d in spoken[f"{i}.intent"]
                    for l in lines(LOCALE / "en-US" / f"{d}.dialog")}
    for sentence in quoted(answer):
        check(sentence in allowed, f"{said}: the intent does not speak {sentence!r}")

# failure table
for row in rows("docs/data-sources.md", "What fails"):
    for dialog in re.findall(r"from `([^`]+)`", row[1]):
        check((LOCALE / "en-US" / f"{dialog}.dialog").is_file() and f'"{dialog}"' in SOURCE,
              f"the skill does not speak {dialog}")

# language table
language_rows = rows("docs/voice-commands.md", "Language")
shipped = {d.name for d in LOCALE.iterdir() if d.is_dir()}
listed = set()
for _, tag, position, crew in language_rows:
    tag = tag.strip("`")
    if position == "not supported":
        check(tag not in shipped, f"{tag} has a locale folder")
        continue
    listed.add(tag)
    for cell, intent in ((position, "where_iss"), (crew, "who_iss")):
        for sentence in quoted(cell):
            check(intent in intents_of(tag, sentence), f"{tag}: {intent} does not hold {sentence!r}")
check(listed == shipped, f"language table differs from locale/: {listed ^ shipped}")
for intent in ("where_iss", "when_iss"):
    for tag in shipped:
        check((LOCALE / tag / f"{intent}.required").is_file(), f"{tag}: no {intent}.required")

# service addresses
addresses = {r[0].strip("`") for r in rows("docs/data-sources.md", "Address")}
used = set(re.findall(r'"(https?://[^"]+)"', SOURCE))
check(addresses == used, f"service addresses differ: {addresses ^ used}")

# entry point
project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["project"]
entry = next(iter(project["entry-points"]["ovos.plugin.skill"]))
check(f"`{entry}`" in PAGES[0].read_text(encoding="utf-8"), f"README does not name {entry}")

for message in errors:
    print(message)
print(f"compared: {len(source)} settings, {len(intent_rows)} intents, "
      f"{len(language_rows)} language rows, {len(addresses)} addresses; differences: {len(errors)}")
sys.exit(1 if errors else 0)
