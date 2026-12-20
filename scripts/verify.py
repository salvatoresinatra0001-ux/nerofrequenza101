"""Verifica offline dell'archivio prima del deploy."""
import json
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1] / "web"


class Document(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs = []
        self.ids = set()
        self.tags = set()
        self.errors = []

    def handle_starttag(self, tag, attrs):
        self.tags.add(tag)
        fields = dict(attrs)
        if "id" in fields:
            if fields["id"] in self.ids:
                self.errors.append(f"ID duplicato {fields['id']}")
            self.ids.add(fields["id"])
        if tag == "img" and "alt" not in fields:
            self.errors.append("Immagine priva di attributo alt")
        for key in ("href", "src"):
            if key in fields:
                self.refs.append(fields[key] or "")


def verify(root):
    root = root.resolve()
    errors = []
    docs = {}
    for path in sorted(root.rglob("*.html")):
        doc = Document()
        doc.feed(path.read_text(encoding="utf-8"))
        doc.close()
        docs[path] = doc
        for tag in sorted({"title", "header", "nav", "main", "footer"} - doc.tags):
            doc.errors.append(f"Manca {tag}")
        errors.extend(f"{path.name} — {msg}" for msg in doc.errors)

    home = root / "index.html"
    graph = {path: set() for path in docs}
    for path, doc in docs.items():
        for ref in doc.refs:
            url = urlsplit(ref)
            if url.scheme in {"https", "mailto", "tel"}:
                continue
            if not ref or url.scheme or url.netloc:
                errors.append(f"{path.name} — indirizzo non valido {ref!r}")
                continue
            name = unquote(url.path)
            base = root if name.startswith("/") else path.parent
            target = (base / name.lstrip("/")).resolve() if name else path
            if target.is_dir():
                target = target / "index.html"
            if root not in target.parents or not target.is_file():
                errors.append(f"{path.name} — destinazione mancante {ref}")
            elif target in docs:
                graph[path].add(target)
                if url.fragment and unquote(url.fragment) not in docs[target].ids:
                    errors.append(f"{path.name} — ancora mancante {ref}")

    directory = docs[root / "siti.html"]
    for domain, expected in ((".netlify.app", 17), (".github.io", 13)):
        links = [u for u in directory.refs if (urlsplit(u).hostname or "").endswith(domain)]
        if len(links) != expected or len(set(links)) != expected:
            errors.append(f"Directory — attesi {expected} indirizzi distinti su {domain}")
    for path, doc in docs.items():
        if doc.refs.count("search.js") != 1:
            errors.append(f"{path.name} — script di ricerca assente o duplicato")
        for category in ("musica", "identita", "fotografia", "design", "attribuzioni"):
            if f"siti.html#{category}" not in doc.refs:
                errors.append(f"{path.name} — categoria mancante {category}")

    seen = set()
    todo = [home]
    while todo:
        current = todo.pop()
        if current not in seen:
            seen.add(current)
            todo.extend(graph.get(current, ()))
    for path in sorted(docs.keys() - seen):
        errors.append(f"Pagina irraggiungibile {path.name}")

    source = (root / "search.js").read_text(encoding="utf-8")
    entries, _ = json.JSONDecoder().raw_decode(source.split("const entries=", 1)[1].lstrip())
    indexed = [root / row[1] for row in entries]
    if len(docs) != 177 or len(indexed) != 168 or len(set(indexed)) != 168:
        errors.append(f"Attese 177 pagine e 168 schede distinte, trovate {len(docs)} e {len(set(indexed))}")
    for path in set(indexed) - docs.keys():
        errors.append(f"Risultato di ricerca inesistente {path.name}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK — {len(docs)} pagine raggiungibili, {len(indexed)} schede indicizzate")


if __name__ == "__main__":
    verify(ROOT)
