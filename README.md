# BIGOWL-DS
BIGOWL-DS adapts BIGOWL to describe and operate Data Space resources aligned with IDSA, enabling semantic interoperability and execution in TITAN.

## BIGOWL's original documentation

To view BIGOWL's original documentation, please refer to the official repository:
[KhaosResearch/BIGOWL](https://github.com/KhaosResearch/BIGOWL).

## Ontologies

![BIGOWLWorkflows imports BIGOWLData and BIGOWLAlgorithms. BIGOWLAlgorithms imports BIGOWLData and BIGOWLProblems. BIGOWLProblems imports BIGOWLData.](images/modules.svg)

| Ontology | What it describes |
|---|---|
| [BIGOWL](BIGOWL/index-en.html) | All of the following together |
| [BIGOWLWorkflows](Workflows/index-en.html) | Workflows, tasks, components, parameters and connections |
| [BIGOWLData](Data/index-en.html) | File formats, tables and data types |
| [BIGOWLAlgorithms](Algorithms/index-en.html) | Algorithms that the components run |
| [BIGOWLProblems](Problems/index-en.html) | Problems that the algorithms solve |

There is also a [complete example](examples/workflow.ttl), an [example of optimization](examples/optimization.ttl) with a [query that recommends algorithms](examples/recommend-algorithms.rq), a set of [SHACL shapes](shapes/workflow-shapes.ttl) that check a workflow before it runs, and a list of the [changes in each version](CHANGELOG.md).
