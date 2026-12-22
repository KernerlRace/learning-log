"""Builds the phone app's data: every lesson, exercise, practice problem and note as one course.json.

    python app/build.py OUT_DIR

Writes OUT_DIR/course.json and copies app/index.html next to it. The Python runtime (Pyodide) is not here:
it is published once beside the page under py/.

Each exercise file is split with `ast` into the code the learner is given (imports, helpers like ListNode), the
functions to write (anything that raises NotImplementedError) and the tests in the __main__ block, grouped by
their `print("== name")` headers, so the page can check one function at a time.
"""
from __future__ import annotations

import ast
import json
import re
import shutil
import sys
import textwrap
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def segment(lines: list[str], node: ast.AST) -> str:
    start = min([node.lineno] + [d.lineno for d in getattr(node, "decorator_list", [])])
    return "".join(lines[start - 1 : node.end_lineno])


def raises_not_implemented(node: ast.AST) -> bool:
    for sub in ast.walk(node):
        if isinstance(sub, ast.Raise) and sub.exc is not None:
            exc = sub.exc.func if isinstance(sub.exc, ast.Call) else sub.exc
            if isinstance(exc, ast.Name) and exc.id == "NotImplementedError":
                return True
    return False


def stub_without_docstring(lines: list[str], node: ast.FunctionDef | ast.ClassDef) -> str:
    """The function or class as written, minus its own docstring (the page shows that as text above the editor)."""
    src = segment(lines, node)
    if ast.get_docstring(node) is None:
        return src
    first = min([node.lineno] + [d.lineno for d in node.decorator_list])
    doc = node.body[0]
    keep = [line for i, line in enumerate(src.splitlines(True), start=first) if not doc.lineno <= i <= doc.end_lineno]
    if len(keep) > 1 and not keep[1].strip():                  # the blank line that followed the docstring
        del keep[1]
    return "".join(keep)


def header_name(stmt: ast.stmt) -> str | None:
    """`print("== name")` or `print("\\n== name")` -> name."""
    if (isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call) and isinstance(stmt.value.func, ast.Name)
            and stmt.value.func.id == "print" and stmt.value.args and isinstance(stmt.value.args[0], ast.Constant)):
        text = str(stmt.value.args[0].value).strip()
        if text.startswith("== "):
            return text[3:].strip()
    return None


def parse_exercises(path: Path) -> dict:
    src = path.read_text(encoding="utf-8")
    lines = src.splitlines(True)
    tree = ast.parse(src)
    parts, exercises, main = [], [], None
    for i, node in enumerate(tree.body):
        if i == 0 and isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant):
            continue                                            # module docstring
        if isinstance(node, ast.If) and "__main__" in ast.unparse(node.test):
            main = node
            continue
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)) and raises_not_implemented(node):
            stub = stub_without_docstring(lines, node)
            parts.append({"kind": "exercise", "name": node.name, "src": stub})
            exercises.append({"name": node.name, "doc": textwrap.dedent(ast.get_docstring(node) or ""), "stub": stub})
        else:
            parts.append({"kind": "given", "name": getattr(node, "name", ""), "src": segment(lines, node)})
    assert main is not None, f"{path}: no __main__ block"

    prelude, groups, current = [], {}, None
    for stmt in main.body:
        name = header_name(stmt)
        if name is not None:
            current = name
            groups[current] = []
        elif current is None:
            prelude.append(stmt)
        else:
            groups[current].append(stmt)

    def code(stmts: list[ast.stmt]) -> str:
        return textwrap.dedent("".join(segment(lines, s) + ("\n" if not segment(lines, s).endswith("\n") else "")
                                       for s in stmts))

    if not groups:                                              # a practice file: one function, one run()
        assert len(exercises) == 1, f"{path}: tests have no '== name' headers but there are {len(exercises)} functions"
        return {"parts": parts, "exercises": exercises, "prelude": "", "groups": {exercises[0]["name"]: code(prelude)}}
    names = {e["name"] for e in exercises}
    assert set(groups) == names, f"{path}: test groups {sorted(groups)} != functions {sorted(names)}"
    return {"parts": parts, "exercises": exercises, "prelude": code(prelude), "groups": {k: code(v) for k, v in groups.items()}}


def lesson_hours(readme: str) -> dict[str, str]:
    return {m[0]: m[1] for m in re.findall(r"^\| (\d\d) \| .*? \| (\d+) \|", readme, flags=re.M)}


def practice_timers(readme: str) -> dict[str, str]:
    return {m[0]: m[1] for m in re.findall(r"^\| (\d\d) \| .*? \| (\d+) min \|", readme, flags=re.M)}


def doc_title(md: str, fallback: str) -> str:
    m = re.search(r"^#\s+(.+)$", md, flags=re.M)
    return m.group(1).strip() if m else fallback


def lesson_questions(md: str) -> list[str]:
    """The bullets of a lesson's "## Проверь себя" section."""
    section = re.search(r"^## Проверь себя\s*\n(.*?)(?=^## |\Z)", md, flags=re.M | re.S)
    return [line[2:].strip() for line in section.group(1).splitlines() if line.startswith("- ")] if section else []


def parse_answers(path: Path) -> dict[str, list[dict]]:
    """course/answers.md: "## NN" per lesson, "### question" per question, the answer below it."""
    answers: dict[str, list[dict]] = {}
    for block in re.split(r"^## ", path.read_text(encoding="utf-8"), flags=re.M)[1:]:
        num, _, body = block.partition("\n")
        items = re.split(r"^### ", body, flags=re.M)[1:]
        answers[num.strip()] = [{"q": item.partition("\n")[0].strip(), "a": item.partition("\n")[2].strip()}
                                for item in items]
    return answers


def load_plan(path: Path, known: set[str]) -> dict:
    """course/plan.json, with its arithmetic checked: weeks are Monday to Sunday without gaps, and both the weeks and
    the budget of a level add up to its hours. `known` holds the lesson numbers listed in the course README."""
    plan = json.loads(path.read_text(encoding="utf-8"))
    expected = None
    for level in plan["levels"]:
        name = f"plan.json level {level['n']}"
        start, end = date.fromisoformat(level["from"]), date.fromisoformat(level["to"])
        assert expected in (None, start), f"{name} starts {start}, expected {expected}"
        assert start.weekday() == 0 and end == start + timedelta(days=7 * len(level["weeks"]) - 1), f"{name}: weeks"
        assert sum(w.get("h", 18) for w in level["weeks"]) == level["hours"], f"{name}: hours of the weeks"
        assert sum(hours for hours, _ in level["budget"]) == level["hours"], f"{name}: hours of the budget"
        assert sum(minutes for minutes, *_ in level["day"]) == 180, f"{name}: a day is 3 hours"
        assert set(level["lessons"]) <= known, f"{name}: unknown lessons {set(level['lessons']) - known}"
        expected = end + timedelta(days=1)
    return plan


def build() -> dict:
    course = ROOT / "course"
    hours = lesson_hours((course / "README.md").read_text(encoding="utf-8"))
    answers = parse_answers(course / "answers.md")
    lessons = []
    for md_path in sorted(course.glob("[0-9][0-9]-*.md")):
        num = md_path.name[:2]
        md = md_path.read_text(encoding="utf-8")
        ex_path = course / f"{num}_exercises.py"
        title = re.sub(r"^\d\d\.\s*", "", doc_title(md, md_path.stem))
        qa = answers.get(num, [])
        questions = lesson_questions(md)
        assert [x["q"] for x in qa] == questions, (
            f"answers.md ## {num} questions differ from {md_path.name}:\n{[x['q'] for x in qa]}\n{questions}")
        lessons.append({"id": f"l{num}", "num": num, "title": title, "hours": hours.get(num, ""),
                        "path": f"course/{md_path.name}", "md": md, "qa": qa,
                        "ex": parse_exercises(ex_path) if ex_path.exists() else None})

    practice_dir = ROOT / "practice"
    timers = practice_timers((practice_dir / "README.md").read_text(encoding="utf-8"))
    practice = []
    for py_path in sorted(practice_dir.glob("[0-9][0-9]_*.py")):
        num = py_path.name[:2]
        module = ast.parse(py_path.read_text(encoding="utf-8"))
        doc = ast.get_docstring(module) or ""
        doc = re.sub(r"\n\s*Run:.*$", "", doc.strip(), flags=re.S)         # the "Run: python ..." line is for the PC
        # first paragraph: "Two Sum (easy)", possibly followed by "· REVIEW: ..." running over several lines
        head, _, rest = doc.partition("\n\n")
        m = re.match(r"(.*?)\s*\((easy|medium|hard)\)\s*(?:·\s*)?(.*)$", head.strip(), flags=re.S)
        note = " ".join(m.group(3).split()) if m else ""
        practice.append({"id": f"p{num}", "num": num, "title": m.group(1) if m else head.strip(),
                         "level": m.group(2) if m else "", "minutes": timers.get(num, ""),
                         "md": (f"**{note}**\n\n" if note else "") + rest,
                         "ex": parse_exercises(py_path)})

    docs = []
    for rel in ["course/README.md", "method/how-i-learn-to-code.md", "method/how-to-solve-a-problem.md",
                "practice/README.md", *sorted(str(p.relative_to(ROOT)).replace("\\", "/")
                                            for p in (ROOT / "notes").rglob("*.md") if p.name != "README.md")]:
        p = ROOT / rel
        if not p.exists():
            continue
        md = p.read_text(encoding="utf-8")
        slug = re.sub(r"[^a-z0-9]+", "-", rel.lower().removesuffix(".md")).strip("-")
        docs.append({"id": f"d-{slug}", "path": rel, "title": doc_title(md, p.stem), "md": md})

    return {"lessons": lessons, "practice": practice, "docs": docs, "plan": load_plan(course / "plan.json", set(hours)),
            "check": (course / "_check.py").read_text(encoding="utf-8"),
            "repo": "https://github.com/KernerlRace/learning-log/blob/main/"}


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    data = build()
    (out / "course.json").write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
    shutil.copy(Path(__file__).parent / "index.html", out / "index.html")
    n_ex = sum(len(x["ex"]["exercises"]) for x in data["lessons"] + data["practice"] if x["ex"])
    print(f"{len(data['lessons'])} lessons, {len(data['practice'])} problems, {n_ex} exercises, "
          f"{len(data['docs'])} notes -> {out / 'course.json'} ({(out / 'course.json').stat().st_size // 1024} KB)")
