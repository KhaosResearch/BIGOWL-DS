"""Writes the introduction of each page: its text, its diagram, its part of the examples and the table of prefixes.

Usage: python scripts/render-introductions.py <output folder>. The texts and diagrams are in scripts/pages.
"""
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGES = ROOT / "scripts/pages"
PREFIXES = {
    "data": "https://w3id.org/BIGOWLData/",
    "wf": "https://w3id.org/BIGOWLWorkflows/",
    "alg": "https://w3id.org/BIGOWLAlgorithms/",
    "prob": "https://w3id.org/BIGOWLProblems/",
    "dmop": "http://www.e-lico.eu/ontologies/dmo/DMOP/DMOP.owl#",
    "opmw": "http://www.opmw.org/ontology/",
    "opmv": "http://purl.org/net/opmv/ns#",
    "prov": "http://www.w3.org/ns/prov#",
    "dcterms": "http://purl.org/dc/terms/",
    "vann": "http://purl.org/vocab/vann/",
    "owl": "http://www.w3.org/2002/07/owl#",
    "rdf": "http://www.w3.org/1999/02/22-rdf-syntax-ns#",
    "rdfs": "http://www.w3.org/2000/01/rdf-schema#",
    "xsd": "http://www.w3.org/2001/XMLSchema#",
}
HEADING = ('<h2 id="intro" class="list">Introduction <span class="backlink"> back to <a href="#toc">ToC</a></span></h2>')

# "# --- Name" starts each part of an example.
EXAMPLE = {}
for file in sorted((ROOT / "docs/examples").glob("*.ttl")):
    parts = re.split(r"^# --- (.+)\n", file.read_text("utf-8"), flags=re.M)
    EXAMPLE |= {name: text.strip() for name, text in zip(parts[1::2], parts[2::2])}
EXAMPLE["Query"] = (ROOT / "docs/examples/recommend-algorithms.rq").read_text("utf-8").strip()


def introduction(name):
    text = (PAGES / f"{name}.html").read_text("utf-8")
    svg = (PAGES / f"{name}.svg").read_text("utf-8")
    text = text.replace("{{diagram}}", f'<div style="overflow-x:auto;margin:1em 0">{svg}</div>')
    text = re.sub(r"{{example (.+)}}", lambda m: f"<pre>{html.escape(EXAMPLE[m[1]], quote=False)}</pre>", text)
    ontology = (ROOT / f"docs/{name}/ontology.nt").read_text("utf-8")
    rows = "".join(f"<tr><td><b>{p}</b></td><td>&lt;{ns}&gt;</td></tr>\n" for p, ns in PREFIXES.items() if f"<{ns}" in ontology)
    return (f'{HEADING}\n{text}\n<div id="namespacedeclarations"><h3 id="ns" class="list">Namespace declarations</h3>\n'
            f'<div align="center"><table><caption>Namespaces used in the document</caption>\n<tbody>\n{rows}</tbody></table></div></div>\n')


out = Path(sys.argv[1])
for page in sorted(PAGES.glob("*.svg")):
    (out / f"{page.stem}-introduction.html").write_text(introduction(page.stem), "utf-8")
