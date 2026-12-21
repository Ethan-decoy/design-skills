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


def section_ids(file):
    """Match the plain Markdown headings used in the skill references."""
    titles = re.findall(r"^#{1,6} +(.+)$", file.read_text(encoding="utf-8"), re.MULTILINE)
    return {re.sub(r"[^\w -]", "", title.strip().lower()).replace(" ", "-") for title in titles}


def check_skill(path):
    folder = path.parent
    name = folder.name
    require(re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) and len(name) <= 64, name)
    text = path.read_text(encoding="utf-8")
    head, body = text.split("\n---\n", 1)
    require(head.startswith("---\n") and body.strip(), path)
    meta = yaml.safe_load(head)
    require(meta["name"] == name, path)
    desc = meta["description"]
    require(isinstance(desc, str) and desc.strip() and len(desc) <= 1024, path)

    refs = set()
    for link in re.findall(r"\]\(([^)]+)\)", body):
        if link.startswith(("https://", "http://", "#")):
            continue
        target, _, section = link.partition("#")
        file = (folder / target).resolve()
        require(file.is_relative_to(folder.resolve()) and file.is_file(), f"{path}: {link}")
        if section and file.suffix == ".md":
            require(section in section_ids(file), f"Missing section in {path}: {link}")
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
