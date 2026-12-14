"""Check repository packaging and case definitions, or score observed skill selections."""

import argparse
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "evals" / "requests.json"


def require(ok, message):
    if not ok:
        raise ValueError(message)


def check_skill(path):
    folder = path.parent
    name = folder.name
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name)
    refs = set()
    for doc in (path, folder / "SKILL.en.md"):
        text = doc.read_text(encoding="utf-8")
        head, body = text.split("\n---\n", 1)
        require(head.startswith("---\n") and body.strip(), doc)
        meta = yaml.safe_load(head)
        require(meta["name"] == name, doc)
        desc = meta["description"]
        require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024, doc)
        for link in re.findall(r"\]\(([^)]+)\)", body):
            if link.startswith(("https://", "http://", "#")):
                continue
            file = (folder / link.split("#")[0]).resolve()
            require(file.is_relative_to(folder.resolve()) and file.is_file(), f"{doc}: {link}")
            if doc == path:
                refs.add(file)
    for ref in (folder / "references").glob("*.md"):
        require(ref.resolve() in refs, f"Reference missing from {path}: {ref.name}")
    optional = folder / "agents" / "openai.yaml"
    if optional.exists():
        interface = yaml.safe_load(optional.read_text(encoding="utf-8"))["interface"]
        require(25 <= len(interface["short_description"]) <= 64, optional)
        require(f"${name}" in interface["default_prompt"], optional)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--observed", type=Path, help="JSON mapping request IDs to lists of loaded skills")
    args = parser.parse_args()
    paths = sorted(ROOT.glob("*/SKILL.md"))
    names = {p.parent.name for p in paths}
    cases = json.loads(CASES.read_text(encoding="utf-8"))
    require(paths and cases, "Missing skills or cases")
    for path in paths:
        check_skill(path)
    expected = {}
    for case in cases:
        key = str(case["id"])
        skills = case["skills"]
        require(key not in expected and case["query"].strip(), key)
        require(isinstance(skills, list) and len(set(skills)) == len(skills), key)
        require(set(skills) <= names, key)
        expected[key] = set(skills)
    require(set.union(*expected.values()) == names, "Skills without positive examples")
    require(set() in expected.values(), "Missing negative examples")
    print(f"Checked {len(paths)} skill packages and {len(cases)} case definitions.")
    if args.observed:
        actual = json.loads(args.observed.read_text(encoding="utf-8-sig"))
        require(isinstance(actual, dict) and actual.keys() == expected.keys(), "Case ID mismatch")
        misses = 0
        for key, wanted in expected.items():
            values = actual[key]
            require(isinstance(values, list) and all(isinstance(x, str) for x in values), key)
            got = set(values)
            if got != wanted:
                misses += 1
                print(f"{key}: missing {sorted(wanted - got)}, extra {sorted(got - wanted)}")
        print(f"Exact matches: {len(cases) - misses}/{len(cases)}")
        if misses:
            raise SystemExit(1)


if __name__ == "__main__":
    main()
