"""Checks the generated site: the serializations of each ontology agree, its page is complete and the examples are valid.

Usage: python scripts/check-docs.py [site folder]   (default: build/site). Needs rdflib and pyshacl.
"""
import html
import re
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import OWL, RDF, RDFS, Graph, URIRef
from rdflib.compare import isomorphic
from rdflib.namespace import DCTERMS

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
    visible = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", page))
    for what in (RDFS.label, DCTERMS.description):
        for term, text in main.subject_objects(what):
            if str(term) in terms and (" ".join(text.split()) in visible) != (text.language == "en") and len(text) > 25:
                errors.append(f"{name}: the page {'does not show' if text.language == 'en' else 'shows in Spanish'} '{text}'")
    ontology = next(main.subjects(RDF.type, OWL.Ontology))
    for predicate in (OWL.versionInfo, URIRef("http://purl.org/dc/terms/modified")):
        errors += [f"{name}: the page does not show {v}" for v in main.objects(ontology, predicate) if str(v).split("T")[0] not in page]
    for text in ("Namespaces used", "Latest version", "doi:10.1016/j.eswa.2018.08.026"):
        if text not in page:
            errors.append(f"{name}: the page has no '{text}'")
    if re.search("place ?holder text|Add your references|{{", page):
        errors.append(f"{name}: the page has placeholder text")
    if re.search(r'(src|href)="(null)?"', page):
        errors.append(f"{name}: the page has an empty link or image")
    # The links of our own texts and diagrams. Jekyll turns the .md files into .html.
    for link in sorted(set(re.findall(r'href="((?:#|\.\./)[^"]*)"', page))):
        file, _, anchor = link.partition("#")
        target = folder / file if file else folder / "index-en.html"
        if not target.is_file() and not target.with_suffix(".md").is_file():
            errors.append(f"{name}: broken link {link}")
        elif anchor and f'id="{anchor}"' not in html.unescape(target.read_text(encoding="utf-8")):
            errors.append(f"{name}: broken link {link}")
    if page.count('location.hash.startsWith("#/")') != 1:
        errors.append(f"{name}: the page does not open at the term of a w3id.org address")
    if not (folder / "webvowl/data/ontology.json").is_file():
        errors.append(f"{name}: no WebVOWL data")
    print(f"{name}: {len(terms)} terms")

bigowl = Graph().parse(SITE / "BIGOWL/ontology.ttl")
shapes = Graph().parse(SITE / "shapes/workflow-shapes.ttl")
for name in ("workflow.ttl", "optimization.ttl"):
    example = Graph().parse(SITE / "examples" / name)
    unknown = {x for t in example for x in t if "w3id.org/BIGOWL" in x or "DMOP.owl#" in x} - set(bigowl.subjects())
    errors += [f"{name} uses {x}, which does not exist" for x in sorted(unknown)]
    conforms, _, report = validate(example + bigowl, shacl_graph=shapes, advanced=True)
    if not conforms:
        errors.append(f"{name} does not follow the shapes:\n{report}")
example.parse(SITE / "examples/workflow.ttl")
query = (SITE / "examples/recommend-algorithms.rq").read_text("utf-8")
for problem, wanted in {"deliveryRoute": [("nsga2", 3), ("antColony", 1)], "flowerClassification": [("nearestNeighbours", 2)]}.items():
    rows = example.query(query.replace("{ ex:deliveryRoute }", f"{{ ex:{problem} }}"))
    found = [(str(algorithm).rsplit("/", 1)[-1], int(features)) for algorithm, features in rows]
    if found != wanted:
        errors.append(f"recommend-algorithms.rq gives {found} for {problem}")
if errors:
    sys.exit("\n".join(["", *errors]))
print("Everything is in order")
