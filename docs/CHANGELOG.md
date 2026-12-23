# Changes

## 1.2.0

- Every class, property and individual has a label and a description in English. Version 1.1.0 said so, but 88 terms still had no description.
- `Workflows` imports `Data` and `Algorithms` again, as its description says, and `Algorithms` imports `Problems`, which it uses.
- The descriptions of `Data` and `Algorithms` no longer mention classes and equivalences that BIGOWL-DS does not have, such as `OptimizationAlgorithm`.
- `BIGOWL` is generated from the four modules, so it cannot differ from them.
- The license is a link to the MIT license instead of a text with an invalid type, and the preferred namespace ends in `/`, like the IRIs of the terms.
- Labels with joined words or typing errors are corrected, such as "is aversion of".
- Each page has an introduction, a diagram, an example and references.
- No IRI has been removed or renamed, and no logical definition has changed.

## 1.1.0

- New data classes: `Csv`, `Xlsx`, `Spss`, `GeoJson`, `Xml`, `Owl`, `SecurityModel`, `Png`, `Svg`, `GeoRaster`, `Docx`, `ShapefileZip`, `NumpyArray`, `ModelFile`, `Onnx`, `Hdf5` and `Pickle`.
- A table is no longer a kind of `Text`, because an Excel workbook is not plain text. `Csv` is both a table and text.
- `mayBeReadAs` marks pairs that sometimes match, such as an XML file that holds an OWL ontology.
- Labels for the BIGOWL classes and properties that lacked them, and some descriptions.
- No IRI has been removed or renamed.
