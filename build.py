#!/usr/bin/env python3
"""Valida reading-list.yaml e regenera a lista dentro do README.md.

Uso:
    python build.py          # valida e reescreve o README
    python build.py --check  # só confere; sai com erro se o README estiver desatualizado
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "reading-list.yaml"
README = ROOT / "README.md"
BEGIN = "<!-- BEGIN LIST: gerado por build.py a partir de reading-list.yaml, não edite à mão -->"
END = "<!-- END LIST -->"

# Ordem em que as seções aparecem no README.
STATUSES = {
    "reading": "Lendo agora",
    "to-read": "Na fila",
    "done": "Lidos",
    "dropped": "Abandonados",
}
TYPES = {
    "paper": "paper",
    "book": "livro",
    "article": "artigo",
    "essay": "ensaio",
    "post": "post",
    "course": "curso",
    "video": "vídeo",
    "talk": "palestra",
}
REQUIRED = ("title", "authors", "status")
OPTIONAL = ("year", "type", "url", "topics", "added", "finished", "rating", "notes")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class Loader(yaml.SafeLoader):
    """SafeLoader que mantém datas como texto, para validá-las com mensagem clara."""


Loader.yaml_implicit_resolvers = {
    first: [(tag, rx) for tag, rx in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load() -> list[dict]:
    try:
        with DATA.open(encoding="utf-8") as f:
            items = yaml.load(f, Loader=Loader) or []
    except yaml.YAMLError as e:
        sys.exit(f"{DATA.name} não é um YAML válido:\n{e}")
    if not isinstance(items, list):
        sys.exit(f"{DATA.name}: o arquivo deve ser uma lista de itens (cada um começando com '- ').")
    return items


def as_date(value, field: str, errors: list[str], where: str) -> str | None:
    if value is None:
        return None
    if isinstance(value, str) and DATE_RE.match(value):
        try:
            return dt.date.fromisoformat(value).isoformat()
        except ValueError:
            pass
    errors.append(f"{where}: '{field}' deve ser uma data AAAA-MM-DD, veio {value!r}")
    return None


def validate(items: list[dict]) -> list[dict]:
    errors: list[str] = []
    clean: list[dict] = []
    seen: set[str] = set()
    for i, item in enumerate(items, 1):
        if not isinstance(item, dict):
            errors.append(f"item {i}: deveria ser um bloco com campos, veio {item!r}")
            continue
        where = f"item {i} ({item.get('title', 'sem título')!r})"
        for key in REQUIRED:
            if not item.get(key):
                errors.append(f"{where}: falta o campo obrigatório '{key}'")
        unknown = set(item) - set(REQUIRED) - set(OPTIONAL)
        if unknown:
            errors.append(f"{where}: campo(s) desconhecido(s) {sorted(unknown)}; confira a grafia")
        status = item.get("status")
        if status and status not in STATUSES:
            errors.append(f"{where}: status {status!r} inválido; use um de {list(STATUSES)}")
        kind = item.get("type")
        if kind is not None and kind not in TYPES:
            errors.append(f"{where}: type {kind!r} inválido; use um de {list(TYPES)}")
        year = item.get("year")
        if year is not None and not isinstance(year, int):
            errors.append(f"{where}: 'year' deve ser um número, veio {year!r}")
        rating = item.get("rating")
        if rating is not None and (not isinstance(rating, int) or not 1 <= rating <= 5):
            errors.append(f"{where}: 'rating' deve ser um inteiro de 1 a 5, veio {rating!r}")
        topics = item.get("topics", [])
        if not isinstance(topics, list) or not all(isinstance(t, str) for t in topics):
            errors.append(f"{where}: 'topics' deve ser uma lista de textos, ex.: [llm, tabular]")
            topics = []
        title = str(item.get("title", "")).strip()
        if title.lower() in seen:
            errors.append(f"{where}: título repetido")
        seen.add(title.lower())
        clean.append(
            {
                **item,
                "title": title,
                "topics": topics,
                "added": as_date(item.get("added"), "added", errors, where),
                "finished": as_date(item.get("finished"), "finished", errors, where),
            }
        )
    if errors:
        print(f"{DATA.name} tem {len(errors)} problema(s):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    return clean


def cell(value) -> str:
    """Texto seguro para uma célula de tabela Markdown."""
    if value is None:
        return ""
    return " ".join(str(value).split()).replace("|", "\\|")


def title_cell(item: dict) -> str:
    title = cell(item["title"])
    return f"[{title}]({item['url']})" if item.get("url") else title


def topics_cell(item: dict) -> str:
    return " ".join(f"`{t}`" for t in item["topics"])


def stars(rating) -> str:
    return "★" * rating + "☆" * (5 - rating) if rating else ""


def table(headers: list[str], rows: list[list[str]]) -> str:
    lines = ["| " + " | ".join(headers) + " |", "|" + "|".join("---" for _ in headers) + "|"]
    lines += ["| " + " | ".join(row) + " |" for row in rows]
    return "\n".join(lines)


def section(status: str, items: list[dict]) -> str:
    if status == "done":
        items = sorted(items, key=lambda x: (x["finished"] or "", x["title"]), reverse=True)
        headers = ["Título", "Autores", "Ano", "Nota", "Terminado", "Comentário"]
        rows = [
            [title_cell(x), cell(x["authors"]), cell(x.get("year")), stars(x.get("rating")),
             cell(x["finished"]), cell(x.get("notes"))]
            for x in items
        ]
    elif status == "dropped":
        items = sorted(items, key=lambda x: x["title"].lower())
        headers = ["Título", "Autores", "Ano", "Por quê"]
        rows = [[title_cell(x), cell(x["authors"]), cell(x.get("year")), cell(x.get("notes"))] for x in items]
    else:
        # Na fila e lendo: agrupa por tópico principal, mais recentes primeiro.
        items = sorted(
            items,
            key=lambda x: ((x["topics"] or ["~"])[0], -(x.get("year") or 0), x["title"].lower()),
        )
        headers = ["Título", "Autores", "Ano", "Tipo", "Tópicos", "Do que se trata"]
        rows = [
            [title_cell(x), cell(x["authors"]), cell(x.get("year")), TYPES.get(x.get("type"), ""),
             topics_cell(x), cell(x.get("notes"))]
            for x in items
        ]
    return f"## {STATUSES[status]} ({len(items)})\n\n" + table(headers, rows)


def render(items: list[dict]) -> str:
    by_status = {s: [x for x in items if x["status"] == s] for s in STATUSES}
    counts = " · ".join(f"{len(v)} {STATUSES[s].lower()}" for s, v in by_status.items())
    parts = [f"**{len(items)} itens**: {counts}"]
    parts += [section(s, v) for s, v in by_status.items() if v]
    return "\n\n".join(parts)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--check", action="store_true", help="não escreve; falha se o README estiver desatualizado")
    args = parser.parse_args()

    body = render(validate(load()))
    readme = README.read_text(encoding="utf-8")
    if BEGIN not in readme or END not in readme:
        sys.exit(f"README.md precisa conter os marcadores:\n{BEGIN}\n{END}")
    head, rest = readme.split(BEGIN, 1)
    _, tail = rest.split(END, 1)
    updated = f"{head}{BEGIN}\n\n{body}\n\n{END}{tail}"

    if updated == readme:
        print("README já está em dia.")
        return
    if args.check:
        sys.exit("README desatualizado: rode `python build.py`.")
    README.write_text(updated, encoding="utf-8")
    print("README atualizado.")


if __name__ == "__main__":
    main()
