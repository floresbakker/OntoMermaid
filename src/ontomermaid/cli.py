"""Process multiple files"""
import argparse
from pathlib import Path

from .components import COMPONENTS
from .generator import generate

def main(argv=None):
    parser = argparse.ArgumentParser(prog="ontomermaid", description=__doc__)
    parser.add_argument("input", nargs="?", type=Path, default=Path("."))
    parser.add_argument("-o", "--output", type=Path, default=Path("output"))
    parser.add_argument("--type", default="ontology",
                        choices=["ontology", "graph", "concept", "shape"])
    parser.add_argument("--notation", default="label",
                        choices=["label", "prefixed IRI", "full IRI"])
    parser.add_argument("--language", default="en")
    parser.add_argument("--namespace", default="https://example.org/mermaid/id/")
    parser.add_argument("--graph", default="https://example.org/mermaid/graph")

    args = parser.parse_args(argv)

    if args.input.is_file():
        if args.input.suffix.lower() not in (".trig", ".ttl"):
            parser.error(f"geen .ttl- of .trig-bestand: {args.input}")
        paths = [args.input]
    elif args.input.is_dir():
        paths = sorted(args.input.iterdir())
    else:
        parser.error(f"bestand of map niet gevonden: {args.input}")
    args.output.mkdir(parents=True, exist_ok=True)

    failed = 0
    for path in paths:
        if path.suffix.lower() not in (".trig", ".ttl"):
            continue
        print(f"Processing: {path.name}")
        try:
            html, data = generate(
                path.read_text(encoding="utf-8"),
                document_namespace=args.namespace,
                graph=args.graph,
                visualized_object=args.type,
                notation_type=args.notation,
                language=args.language,
                include=list(COMPONENTS[args.type]),
            )

            stem = path.stem + ("-ttl" if path.suffix.lower() == ".ttl" else "")
            (args.output / f"{stem}-diagram.html").write_text(html, encoding="utf-8")
            data.serialize(destination=args.output / f"{stem}-mermaid.trig", format="trig")
        except Exception as error:
            failed += 1
            print(f"  Error: {error}")
    return 1 if failed else 0
