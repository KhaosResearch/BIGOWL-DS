# BIGOWL-DS
BIGOWL-DS adapts BIGOWL to describe and operate Data Space resources aligned with IDSA, enabling semantic interoperability and execution in TITAN.

## BIGOWL's original documentation

To view BIGOWL's original documentation, please refer to the official repository:
[KhaosResearch/BIGOWL](https://github.com/KhaosResearch/BIGOWL).


## Data formats and workflow validation (1.1.0)

`docs/Data` describes the formats that workflow components exchange. Each one is a subclass of `Data`, with its usual media type and file extension, so a component can ask for "a table" (`TabularDataSet`) or for "a table in CSV" (`Csv`).

`docs/Workflows` can also tell apart the inputs and outputs of a component (`InputPort`, `OutputPort`), the links between them (`Connection`) and the limits of a parameter (`allowedValue`, `minimumValue`, `maximumValue`, `namesColumnOf`).

`docs/shapes/workflow-shapes.ttl` checks a workflow before it runs. It replaces the SWRL rules of the original BIGOWL, and any SHACL engine with SPARQL support can apply it, such as Apache Jena Fuseki or pySHACL.

| Check | Severity |
|---|---|
| A required input is not connected, a connection lacks an end, the workflow has a cycle | Violation |
| A required parameter is empty, has the wrong type, is out of range or is not an allowed value | Violation |
| A parameter names a column that the received table does not have | Violation |
| The output and the input have different formats | Warning |
| The formats may match, or one of them is not declared | Info |

### Changes in 1.1.0

- New data classes: `Csv`, `Xlsx`, `Spss`, `GeoJson`, `Xml`, `Owl`, `SecurityModel`, `Png`, `Svg`, `GeoRaster`, `Docx`, `ShapefileZip`, `NumpyArray`, `ModelFile`, `Onnx`, `Hdf5` and `Pickle`.
- A table is no longer a kind of `Text`, because an Excel workbook is not plain text. `Csv` is both a table and text.
- `mayBeReadAs` marks pairs that sometimes match, such as an XML file that holds an OWL ontology.
- Labels and descriptions for the classes and properties that lacked them.
- No IRI has been removed or renamed.

## Documentation

The HTML pages are generated from `docs/<module>/ontology.owl` with [Widoco](https://github.com/dgarijo/Widoco), so do not edit them by hand. The `Documentation` workflow builds and checks them in each pull request, and publishes them to the `gh-pages` branch when the change reaches `main`.

When you change an ontology, update its four files (`.owl`, `.ttl`, `.nt` and `.jsonld`): the workflow fails if they do not say the same. To see the result before pushing:

```bash
scripts/generate-docs.sh               # needs Java 17; writes build/site
python scripts/check-docs.py           # needs rdflib
python -m http.server -d build/site    # then open http://localhost:8000/BIGOWL/index-en.html
```
