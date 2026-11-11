---
description: Strategy, Bridge, Pipeline and Factory, with ML examples and when not to use them.
---

# Pattern Catalog

The patterns we use most in the lab. For what patterns are and how to choose one, see
[Design Patterns](../design_patterns.md).

| Pattern                 | Family        | Solves                                            | ML example                               |
| ----------------------- | ------------- | ------------------------------------------------- | ---------------------------------------- |
| [Strategy](strategy.md) | Behavioral    | Several interchangeable ways to do one task       | Data sources, normalizations             |
| [Bridge](bridge.md)     | Structural    | One class per combination of choices              | Datasets: file format and patch sampling |
| [Pipeline](pipeline.md) | Architectural | A chain of processing steps you reorder and tweak | Climate data preprocessing               |
| [Factory](factory.md)   | Creational    | Creating the right objects from a configuration   | Models, optimizers, losses               |

Each page follows the same structure: the problem, the solution with an ML example, and when
not to use the pattern.

Patterns build on each other. Start with [Strategy](strategy.md): the interfaces it introduces
are what make the other patterns work.
