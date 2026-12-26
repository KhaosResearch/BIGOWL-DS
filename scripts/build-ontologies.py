"""Writes the files that are derived from the Turtle of the modules, so nothing is copied by hand.

    python scripts/build-ontologies.py           write them (needs rdflib and Java 17)
    python scripts/build-ontologies.py --check   only check that they are up to date (needs rdflib)

Edit docs/<module>/ontology.ttl. The rest is generated: the .owl, .nt and .jsonld files of every ontology, and the
content of BIGOWL, which is the four modules together. The header of docs/BIGOWL/ontology.ttl is also edited by hand.
"""
import hashlib
import json
import subprocess
import sys
import tempfile
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from rdflib import OWL, RDF, RDFS, BNode, Graph, URIRef
from rdflib.compare import isomorphic, to_canonical_graph
from rdflib.namespace import DCTERMS

DOCS = Path(__file__).resolve().parent.parent / "docs"
MODULES = ("Data", "Workflows", "Algorithms", "Problems")
FORMATS = {"owl": "xml", "nt": "nt", "jsonld": "json-ld"}
TERMS = (OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.NamedIndividual)
ROBOT = "https://github.com/ontodev/robot/releases/download/v1.9.11/robot.jar"
SHA256 = "53cd275c8e4c0dad1fc2c1c34174876795cd7d6b6926e1444adcbb0cb3c7ab26"
PREFIXES = """@prefix : <{0}/> .
@prefix owl: <http://www.w3.org/2002/07/owl#> .
@prefix rdf: <http://www.w3.org/1999/02/22-rdf-syntax-ns#> .
@prefix xml: <http://www.w3.org/XML/1998/namespace> .
@prefix xsd: <http://www.w3.org/2001/XMLSchema#> .
@prefix rdfs: <http://www.w3.org/2000/01/rdf-schema#> .
@base <{0}/> ."""


def iri(name):
    return URIRef("https://w3id.org/BIGOWL" + ("" if name == "BIGOWL" else name))


def read(name, ext="ttl"):
    return Graph().parse(DOCS / name / f"ontology.{ext}", format=FORMATS.get(ext, "turtle"))


def merge(modules):
    """BIGOWL: its own header and everything in the modules except their headers."""
    merged = Graph()
    for triple in read("BIGOWL").triples((iri("BIGOWL"), None, None)):
        merged.add(triple)
    for name, graph in modules.items():
        for triple in graph:
            if triple[0] != iri(name):
                merged.add(triple)
    return merged


def problems(modules):
    """Mistakes that no format conversion would reveal."""
    found = []
    for name, graph in modules.items():
        ours = {s for s in graph.subjects(RDF.type, OWL.AnnotationProperty) if "w3id.org/BIGOWL" in s}
        for term in sorted(ours | {s for t in TERMS for s in graph.subjects(RDF.type, t) if isinstance(s, URIRef)}):
            for what in (RDFS.label, DCTERMS.description):
                if sorted(str(v.language) for v in graph.objects(term, what)) != ["en", "es"]:
                    found.append(f"{name}: {term} needs one {what.split('/')[-1].split('#')[-1]} in English and one in Spanish")
    # A term can appear in several modules, but it must say the same in all of them.
    names = list(modules)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            for term in set(modules[a].subjects()) & set(modules[b].subjects()):
                if isinstance(term, BNode):
                    continue
                for what in (RDFS.label, DCTERMS.description):
                    if set(modules[a].objects(term, what)) != set(modules[b].objects(term, what)):
                        found.append(f"{a} and {b} disagree on the {what.split('/')[-1].split('#')[-1]} of {term}")
                if any(isinstance(o, BNode) for g in (modules[a], modules[b]) for o in g.objects(term)):
                    found.append(f"{term} has a complex definition and is in {a} and {b}: BIGOWL would repeat it")
    headers = {**modules, "BIGOWL": read("BIGOWL")}
    for what in (OWL.versionInfo, DCTERMS.modified):
        values = {str(g.value(iri(n), what)) for n, g in headers.items()}
        if len(values) != 1:
            found.append(f"The ontologies have different {what.split('/')[-1].split('#')[-1]}: {', '.join(sorted(values))}")
    for n, g in headers.items():
        if g.value(iri(n), OWL.versionIRI) != URIRef(f"{iri(n)}/{g.value(iri(n), OWL.versionInfo)}"):
            found.append(f"{n}: the versionIRI does not match the versionInfo")
    return found


def ordered(value):
    """JSON-LD with its sets of values in a fixed order. Inside @list the order has a meaning, so it is kept."""
    if isinstance(value, dict):
        return {k: [ordered(v) for v in x] if k == "@list" else ordered(x) for k, x in value.items()}
    if isinstance(value, list):
        return sorted((ordered(v) for v in value), key=lambda v: json.dumps(v, sort_keys=True))
    return value


def write(name, graph, robot, work):
    folder = DOCS / name
    # The labels of the blank nodes come from their content, so the same ontology always gives the same files.
    graph = to_canonical_graph(graph)
    (folder / "ontology.nt").write_text("".join(sorted(graph.serialize(format="nt").splitlines(True))).lstrip("\n"), "utf-8")
    nodes = json.loads(graph.serialize(format="json-ld"))
    (folder / "ontology.jsonld").write_text(
        json.dumps(ordered(nodes), indent=2, sort_keys=True, ensure_ascii=False) + "\n", "utf-8")
    for ext in ("owl", "ttl"):
        out = work / f"{name}.{ext}"
        subprocess.run(["java", "-jar", robot, "convert", "--catalog", work / "catalog.xml",
                        "-i", folder / "ontology.nt", "-o", out], check=True)
        text = out.read_text("utf-8")
        if ext == "ttl":
            text = PREFIXES.format(iri(name)) + text[text.index("\n\n"):]
        (folder / f"ontology.{ext}").write_text(text, "utf-8")


def get_robot():
    jar = DOCS.parent / "build/robot-1.9.11.jar"
    if not jar.is_file():
        jar.parent.mkdir(exist_ok=True)
        urllib.request.urlretrieve(ROBOT, jar)
    if hashlib.sha256(jar.read_bytes()).hexdigest() != SHA256:
        sys.exit(f"{jar} is not the expected file: delete it and try again")
    return jar


def main():
    modules = {name: read(name) for name in MODULES}
    found = problems(modules)
    if found:
        sys.exit("\n".join(found))
    wanted = {**modules, "BIGOWL": merge(modules)}
    if "--check" not in sys.argv:
        robot = get_robot()
        with tempfile.TemporaryDirectory() as folder:
            work = Path(folder)
            # Take the imports from this folder: w3id.org serves the published version.
            uris = "".join(f'<uri name="{iri(n)}" uri="{(DOCS / n / "ontology.ttl").as_uri()}"/>' for n in MODULES)
            (work / "catalog.xml").write_text(
                f'<catalog prefer="public" xmlns="urn:oasis:names:tc:entity:xmlns:xml:catalog">{uris}</catalog>')
            with ThreadPoolExecutor(3) as pool:
                list(pool.map(lambda item: write(*item, robot, work), wanted.items()))
    stale = [f"docs/{name}/ontology.{ext}" for name, graph in wanted.items() for ext in ("ttl", *FORMATS)
             if not isomorphic(read(name, ext), graph)]
    if stale:
        sys.exit("Out of date, run python scripts/build-ontologies.py:\n" + "\n".join(stale))
    print("Up to date:", ", ".join(f"{n} {len(g)} triples" for n, g in wanted.items()))


main()
