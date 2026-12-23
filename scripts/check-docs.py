"""Checks the generated site: the serializations of each ontology agree and its page is complete.

Usage: python scripts/check-docs.py [site folder]   (default: build/site). Needs rdflib.
"""
import html
import re
import sys
from pathlib import Path

from rdflib import OWL, RDF, Graph, URIRef
from rdflib.compare import isomorphic

SITE = Path(sys.argv[1] if len(sys.argv) > 1 else "build/site").resolve()
FORMATS = {"owl": "xml", "ttl": "turtle", "nt": "nt", "jsonld": "json-ld"}
KINDS = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.NamedIndividual)
errors = []

if not (SITE / "BIGOWL/index-en.html").is_file():
    sys.exit(f"No site in {SITE}: run scripts/generate-docs.sh first")

for folder in sorted(p.parent for p in SITE.glob("*/ontology.owl")):
    name = folder.name
    graphs = {ext: Graph().parse(folder / f"ontology.{ext}", format=f) for ext, f in FORMATS.items()}
    main = graphs["owl"]
    errors += [f"{name}: ontology.{e} differs from ontology.owl" for e, g in graphs.items() if not isomorphic(main, g)]

    page = html.unescape((folder / "index-en.html").read_text(encoding="utf-8"))
    terms = {str(s) for k in KINDS for s in main.subjects(RDF.type, k) if isinstance(s, URIRef)}
    errors += [f"{name}: the page does not list {t}" for t in sorted(terms) if t not in page]
    ontology = next(main.subjects(RDF.type, OWL.Ontology))
    for predicate in (OWL.versionInfo, URIRef("http://purl.org/dc/terms/modified")):
        errors += [f"{name}: the page does not show {v}" for v in main.objects(ontology, predicate) if str(v) not in page]
    for text in ("Namespaces used", "Latest version"):
        if text not in page:
            errors.append(f"{name}: the page has no '{text}'")
    if re.search("place ?holder text|Date issued", page):
        errors.append(f"{name}: the page has placeholder text")
    if re.search(r'(src|href)="(null)?"', page):
        errors.append(f"{name}: the page has an empty link or image")
    if not (folder / "webvowl/data/ontology.json").is_file():
        errors.append(f"{name}: no WebVOWL data")
    print(f"{name}: {len(terms)} terms")

Graph().parse(SITE / "shapes/workflow-shapes.ttl")
if errors:
    sys.exit("\n".join(["", *errors]))
print("Everything is in order")
