---
description: create the right models, losses or optimizers from a configuration string.
---

# Factory

**Problem:** the code that runs an experiment should not know how to build each model, loss or
optimizer. The choice comes from a configuration string.

**Solution:** a function or class whose only job is to create objects. Creation is separate from
execution: swapping a model or optimizer does not touch the training code.

## Simple factory

A `dict` maps each name to what it creates, and a function checks the name and creates it. The
`load_model` function in [Writing Readable Code](../writing_readable_code.md#2-complexity) is one.
The same for optimizers:

```python
from collections.abc import Callable

from torch import nn, optim

# Config names, imported by scripts and tests instead of retyping the strings
ADAM = "adam"
SGD = "sgd"
RMSPROP = "rmsprop"

# Config name -> optimizer class
OPTIMIZERS: dict[str, Callable[..., optim.Optimizer]] = {
    ADAM: optim.Adam,
    SGD: optim.SGD,
    RMSPROP: optim.RMSprop,
}


def create_optimizer(
    name: str, model: nn.Module, learning_rate: float = 1e-3
) -> optim.Optimizer:
    if name not in OPTIMIZERS:
        raise ValueError(
            f"Unknown optimizer {name!r}, expected one of {sorted(OPTIMIZERS)}"
        )
    optimizer_class = OPTIMIZERS[name]
    return optimizer_class(model.parameters(), lr=learning_rate)


optimizer = create_optimizer(name=ADAM, model=model, learning_rate=3e-4)
```

As in the "Even better" [model example](../writing_readable_code.md#2-complexity): the
optimizers are imported classes, not strings, and each config name is defined once as a
constant.

When the dict grows, or entries spread across modules, use a registry instead (the "Advanced"
tab of the same example).

## Abstract factory

Some objects only work together. A classification model needs a classification loss: pair
`nn.CrossEntropyLoss` with a single-output regression model, with targets shaped `(N, 1)` like
its output, and the loss is always zero. The loss reads these targets as probabilities over a
single class, which always has a probability of 1. The model trains on nothing, without an error.

An abstract factory creates a whole family of objects, so they always match:

```python
from abc import ABC, abstractmethod

from torch import nn

NUM_FEATURES = 128
NUM_CLASSES = 10

CLASSIFICATION = "classification"
REGRESSION = "regression"


class ExperimentFactory(ABC):
    @abstractmethod
    def create_model(self) -> nn.Module: ...

    @abstractmethod
    def create_loss(self) -> nn.Module: ...


class ClassificationFactory(ExperimentFactory):
    def create_model(self) -> nn.Module:
        # One logit per class
        return nn.Linear(in_features=NUM_FEATURES, out_features=NUM_CLASSES)

    def create_loss(self) -> nn.Module:
        return nn.CrossEntropyLoss()


class RegressionFactory(ExperimentFactory):
    def create_model(self) -> nn.Module:
        # A single continuous output
        return nn.Linear(in_features=NUM_FEATURES, out_features=1)

    def create_loss(self) -> nn.Module:
        return nn.MSELoss()


FACTORIES: dict[str, ExperimentFactory] = {
    CLASSIFICATION: ClassificationFactory(),
    REGRESSION: RegressionFactory(),
}


def setup_experiment(task: str) -> tuple[nn.Module, nn.Module]:
    if task not in FACTORIES:
        raise ValueError(
            f"Unknown task {task!r}, expected one of {sorted(FACTORIES)}"
        )
    factory = FACTORIES[task]
    return factory.create_model(), factory.create_loss()


model, loss_fn = setup_experiment(task=CLASSIFICATION)
```

Each factory implements the `ExperimentFactory` [interface](strategy.md#defining-the-interface),
so `setup_experiment` works with any of them.

Two objects keep the example short. The factory pays off when each task brings more, such as its
own metrics or data transforms.

## When not to use it

One configuration string maps to one object: a functional factory is enough. For a family of
two objects without setup logic, a dict of pairs also works.

## Further reading

- [Factory Method](https://refactoring.guru/design-patterns/factory-method) and
    [Abstract Factory](https://refactoring.guru/design-patterns/abstract-factory)
    (refactoring.guru): the class-based versions
