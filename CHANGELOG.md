# Changes

## 1.3.0

- Every term has its label and description in Spanish too.
- `Problems`: machine learning problems (`ClassificationProblem`, `RegressionProblem`, `ClusteringProblem`, `ForecastingProblem` and `DimensionalityReductionProblem`) and `OptimizationProblem`, with its number of objectives, variables and constraints.
- `Algorithms`: optimization algorithms (exact, heuristic and metaheuristic), and algorithms of regression, clustering, forecasting, feature extraction and interpolation. New classifiers: `LogisticRegressionAlgorithm` and `NaiveBayesAlgorithm`.
- `dealWith`, `manages` and `encodedBy`, from the original BIGOWL, compare an algorithm with a problem. The page of `Problems` lists recommended features, and there is an example with a query that recommends algorithms. `Algorithm` and `Problem` are disjoint, as in the original.
- `Data`: `Jpeg`, `Video`, `Audio`, `Parquet`, `Xls`, `Ods`, `NetCdf`, `GeoPackage`, `Kml`, `Markdown`, `Yaml`, `Gzip` and `TimeSeries`; models and metrics of regression, clustering and forecasting; and `hasPrimitiveType`, with four types that encode the solutions of an optimization problem.
- `Workflows`: the components `Visualization` and `Optimization`, from the original BIGOWL.
- Two new SHACL checks compare an algorithm with the problem that it solves. They never block a workflow.
- `Problems` and `Algorithms` import `Data`, because they use `DataType`.
- The labels of the classifiers have the full name and not only an abbreviation, such as "Random Forest Training (RF)".
- `versionIRI` includes the version number.
- The pages show the description of each class and property, which was missing.
- The links to a term, such as <https://w3id.org/BIGOWLData/Csv>, open the page at that term.
- No IRI has been removed or renamed, and the only new axiom about an existing term is that `Algorithm` and `Problem` are disjoint.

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
