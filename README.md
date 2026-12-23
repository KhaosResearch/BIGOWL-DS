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

### Changes in 1.2.0

- Every class, property and individual has a label and a description in English. Version 1.1.0 said so, but 88 terms still had no description.
- `Workflows` imports `Data` and `Algorithms` again, as its description says, and `Algorithms` imports `Problems`, which it uses.
- The descriptions of `Data` and `Algorithms` no longer mention classes and equivalences that BIGOWL-DS does not have, such as `OptimizationAlgorithm`.
- `BIGOWL` is generated from the four modules, so it cannot differ from them.
- The license is a link to the MIT license instead of a text with an invalid type, and the preferred namespace ends in `/`, like the IRIs of the terms.
- Labels with joined words or typing errors are corrected, such as "is aversion of".
- No IRI has been removed or renamed, and no logical definition has changed.

### Changes in 1.1.0

- New data classes: `Csv`, `Xlsx`, `Spss`, `GeoJson`, `Xml`, `Owl`, `SecurityModel`, `Png`, `Svg`, `GeoRaster`, `Docx`, `ShapefileZip`, `NumpyArray`, `ModelFile`, `Onnx`, `Hdf5` and `Pickle`.
- A table is no longer a kind of `Text`, because an Excel workbook is not plain text. `Csv` is both a table and text.
- `mayBeReadAs` marks pairs that sometimes match, such as an XML file that holds an OWL ontology.
- Labels for the BIGOWL classes and properties that lacked them, and some descriptions.
- No IRI has been removed or renamed.

## Documentation

The HTML pages are generated from `docs/<module>/ontology.owl` with [Widoco](https://github.com/dgarijo/Widoco), so do not edit them by hand. The `Documentation` workflow builds and checks them in each pull request, and publishes them to the `gh-pages` branch when the change reaches `main`.

To change a module, edit only `docs/<module>/ontology.ttl` and run `scripts/build-ontologies.py`. It writes the `.owl`, `.nt` and `.jsonld` files and the content of `BIGOWL`. The workflow fails if they are out of date or if a term has no label or description. To see the result before pushing:

```bash
python scripts/build-ontologies.py     # needs rdflib and Java 17
scripts/generate-docs.sh               # needs Java 17; writes build/site
python scripts/check-docs.py           # needs rdflib
python -m http.server -d build/site    # then open http://localhost:8000/BIGOWL/index-en.html
```
