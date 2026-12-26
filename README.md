# BIGOWL-DS
BIGOWL-DS adapts BIGOWL to describe and operate Data Space resources aligned with IDSA, enabling semantic interoperability and execution in TITAN.

## BIGOWL's original documentation

To view BIGOWL's original documentation, please refer to the official repository:
[KhaosResearch/BIGOWL](https://github.com/KhaosResearch/BIGOWL).


## Ontologies

![BIGOWLWorkflows imports BIGOWLData and BIGOWLAlgorithms. BIGOWLAlgorithms imports BIGOWLData and BIGOWLProblems. BIGOWLProblems imports BIGOWLData.](docs/images/modules.svg)

[BIGOWL](https://khaosresearch.github.io/BIGOWL-DS/BIGOWL/index-en.html) contains the four modules: [Workflows](https://khaosresearch.github.io/BIGOWL-DS/Workflows/index-en.html), [Data](https://khaosresearch.github.io/BIGOWL-DS/Data/index-en.html), [Algorithms](https://khaosresearch.github.io/BIGOWL-DS/Algorithms/index-en.html) and [Problems](https://khaosresearch.github.io/BIGOWL-DS/Problems/index-en.html). Each page has its own diagram and an example.

## Data formats and workflow validation

`docs/Data` describes the formats that workflow components exchange. Each one is a subclass of `Data`, with its usual media type and file extension, so a component can ask for "a table" (`TabularDataSet`) or for "a table in CSV" (`Csv`).

`docs/Workflows` can also tell apart the inputs and outputs of a component (`InputPort`, `OutputPort`), the links between them (`Connection`) and the limits of a parameter (`allowedValue`, `minimumValue`, `maximumValue`, `namesColumnOf`).

`docs/shapes/workflow-shapes.ttl` checks a workflow before it runs. It replaces the SWRL rules of the original BIGOWL, and any SHACL engine with SPARQL support can apply it, such as Apache Jena Fuseki or pySHACL.

| Check | Severity |
|---|---|
| A required input is not connected, a connection lacks an end, the workflow has a cycle | Violation |
| A required parameter is empty, has the wrong type, is out of range or is not an allowed value | Violation |
| A parameter names a column that the received table does not have | Violation |
| The output and the input have different formats | Warning |
| The algorithm does not manage the type of data that encodes the solutions of its problem | Warning |
| The formats may match, or one of them is not declared | Info |
| The algorithm does not say that it deals with a feature of its problem | Info |

## Choosing an algorithm

`docs/Problems` classifies the problems and `docs/Algorithms` the algorithms. A problem declares its features (`hasFeature`) and the type of data that encodes its solutions (`encodedBy`). An algorithm declares the features that it can handle (`dealWith`) and the type of data that it works with (`manages`). The query [recommend-algorithms.rq](docs/examples/recommend-algorithms.rq) compares them, and [optimization.ttl](docs/examples/optimization.ttl) is an example.

See the [changes in each version](docs/CHANGELOG.md) and a [complete example](docs/examples/workflow.ttl) of a workflow.

## Documentation

The HTML pages are generated from `docs/<module>/ontology.owl` with [Widoco](https://github.com/dgarijo/Widoco), so do not edit them by hand. The `Documentation` workflow builds and checks them in each pull request, and publishes them to the `gh-pages` branch when the change reaches `main`.

The introduction, the diagram and the references of each page are in `scripts/pages`. The examples on the pages are taken from `docs/examples`, and the workflow checks them with the SHACL shapes.

To change a module, edit only `docs/<module>/ontology.ttl` and run `scripts/build-ontologies.py`. It writes the `.owl`, `.nt` and `.jsonld` files and the content of `BIGOWL`. The workflow fails if they are out of date or if a term has no label or description in English and in Spanish. To see the result before pushing:

```bash
python scripts/build-ontologies.py     # needs rdflib and Java 17
scripts/generate-docs.sh               # needs Java 17; writes build/site
python scripts/check-docs.py           # needs rdflib and pyshacl
python -m http.server -d build/site    # then open http://localhost:8000/BIGOWL/index-en.html
```
