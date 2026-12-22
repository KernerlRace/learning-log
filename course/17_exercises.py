"""Упражнения к уроку 17 (файлы и JSON).    python course/17_exercises.py"""
import json
import tempfile
from pathlib import Path

from _check import run


def count_nonempty_lines(path: Path) -> int:
    """Сколько в файле строк, где есть хоть что-то кроме пробелов. Читать построчно, через with."""
    raise NotImplementedError


def load_json(path: Path, default):
    """Прочитать JSON из файла. Файла нет — вернуть default (ничего не создавать)."""
    raise NotImplementedError


def save_json(path: Path, data) -> None:
    """Записать data как JSON: русские буквы читаемые, отступ 2. Папки создать, если их нет.
    Писать через временный файл рядом и replace, чтобы сбой не испортил старые данные."""
    raise NotImplementedError


def append_record(path: Path, record: dict) -> None:
    """Дописать одну запись в JSONL-файл, старые строки не трогать. Файла может ещё не быть."""
    raise NotImplementedError


def read_records(path: Path) -> list[dict]:
    """Все записи JSONL-файла по порядку. Пустые строки пропустить."""
    raise NotImplementedError


def files_by_suffix(folder: Path) -> dict[str, int]:
    """Сколько файлов каждого типа во всей папке с подпапками: {".py": 3, ".md": 1}.
    Папки не считать. Подсказка: folder.rglob("*")."""
    raise NotImplementedError


if __name__ == "__main__":
    holder = tempfile.TemporaryDirectory()
    tmp = Path(holder.name)
    (tmp / "a.txt").write_text("раз\n\n  \nдва\nтри", encoding="utf-8")
    (tmp / "old.json").write_text('{"имя": "Аня"}', encoding="utf-8")
    (tmp / "log.jsonl").write_text('{"id": 1}\n\n{"id": 2}\n', encoding="utf-8")
    (tmp / "tree" / "sub.dir").mkdir(parents=True)
    for name in ["tree/a.py", "tree/sub.dir/b.py", "tree/sub.dir/c.md"]:
        (tmp / name).write_text("", encoding="utf-8")

    def saved(name, data):
        save_json(tmp / name, data)
        return (tmp / name).read_text(encoding="utf-8")

    def appended(name, *records):
        for record in records:
            append_record(tmp / name, record)
        return [json.loads(line) for line in (tmp / name).read_text(encoding="utf-8").splitlines()]

    print("== count_nonempty_lines")
    run([("three", lambda: count_nonempty_lines(tmp / "a.txt"), 3)])
    print("\n== load_json")
    run([("exists", lambda: load_json(tmp / "old.json", {}), {"имя": "Аня"}),
         ("missing", lambda: load_json(tmp / "nope.json", []), []),
         ("not created", lambda: (load_json(tmp / "nope2.json", 0), (tmp / "nope2.json").exists())[1], False)])
    print("\n== save_json")
    run([("readable russian", lambda: '"город": "Київ"' in saved("x.json", {"город": "Київ"}), True),
         ("indent", lambda: saved("y.json", {"a": 1}).strip(), '{\n  "a": 1\n}'),
         ("new folder", lambda: json.loads(saved("deep/er/z.json", [1, 2])), [1, 2]),
         ("overwrite", lambda: (saved("w.json", [1] * 50), json.loads(saved("w.json", [2])))[1], [2]),
         ("no temp files left", lambda: (saved("only/k.json", 1), sorted(p.name for p in (tmp / "only").iterdir()))[1], ["k.json"])])
    print("\n== append_record")
    run([("new file", lambda: appended("n1.jsonl", {"id": 1}), [{"id": 1}]),
         ("keeps old", lambda: appended("n2.jsonl", {"id": 1}, {"id": 2}, {"t": "да"}), [{"id": 1}, {"id": 2}, {"t": "да"}])])
    print("\n== read_records")
    run([("skips blank", lambda: read_records(tmp / "log.jsonl"), [{"id": 1}, {"id": 2}])])
    print("\n== files_by_suffix")
    run([("tree", lambda: files_by_suffix(tmp / "tree"), {".py": 2, ".md": 1})],
        same=lambda got, want: dict(got) == want)
