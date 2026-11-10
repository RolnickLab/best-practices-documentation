---
description: lower the cognitive load of your code with readability, simple logic and discoverability.
---

# Writing Readable Code

You read code far more often than you write it. Good code keeps the **cognitive load** low:
the effort needed to understand it. Three things lower it:

- **Readability:** the code is easy to read.
- **Low complexity:** the logic is easy to follow.
- **Discoverability:** you can find what you need without reading the whole codebase.

!!! Warning "Notice"

    Examples in this section are naive implementations for demonstration purposes only.

## 1. Readability

Can you explain what this function does?

```python title="Bad"
def process(data, _val, *args, **kwargs):
    def inner(items, mapping={"count": 0}):
        global L
        for i in range(len(items)):
            for key in items[i].keys():
                if key == "a":
                    for j in range(1, 10):
                        if j % 2 == 0:
                            if items[i][key] > args[0]:
                                try:
                                    if items[i][key] > 100:
                                        process(items[i + 1 :], _val)
                                    else:
                                        mapping["count"] += 1
                                        if mapping["count"] > 0:
                                            if _val and items[i].get("b"):
                                                res = eval(
                                                    f"{items[i]['a']} * "
                                                    f"{items[i]['b']}"
                                                )
                                                if res > 50:
                                                    L.append(res)
                                except Exception:
                                    pass
                        elif j == 7:
                            items[i][key] = items[i][key] * 1
                else:
                    continue
        return L

    result = inner(data)
    return result
```

Neither can its author, a month later. Its problems:

- **Names say nothing:** `process`, `inner`, `L`, `_val`, `args[0]`.
- **Ten levels of nesting:** you must hold every condition in your head at once.
- **Hidden state:** a `global` list, and a mutable default argument (`mapping={...}`) that
    keeps its value between calls.
- **Errors are hidden:** `except Exception: pass` turns every bug into a silent wrong result.
- **`eval`** to multiply two numbers: slow, and a security risk.
- **Dead code:** `* 1` and `if mapping["count"] > 0` change nothing.

To fix it:

- Name things after what they mean in your domain (`threshold`, `scores`), not their type.
- Keep nesting shallow: return or `continue` early instead of wrapping everything in `if`.
- Pass state in and return results, instead of using globals.
- Catch only the exceptions you expect and can handle.

Linters such as `ruff` flag several of these for you, once you enable rules beyond the defaults
(for example `B`, `S` and `C90`). See
[How to Get Your Code Reviewed](howto/code_review.md).

## 2. Complexity

A long `if/elif` chain is a common pattern that does not look complex at first. Each tab below
improves on the previous one:

=== "Bad"

    ```python
    def load_model(model_type: str,
                   num_classes: int, 
                   pretrained: bool = True) -> nn.Module:
        if model_type == "resnet50":
            model = timm.create_model("resnet50", 
                                      pretrained=pretrained, 
                                      num_classes=num_classes)
        elif model_type == "timm_convnext-t":
            model = timm.create_model(
                "convnext_tiny", 
                pretrained=pretrained, 
                num_classes=num_classes
            )
        elif model_type == "timm_vit-b16-128":
            model = timm.create_model(
                "vit_base_patch16_224",
                pretrained=pretrained,
                img_size=128,
                num_classes=num_classes,
            )
        # ...one branch per model
        else:
            raise RuntimeError(f"Model {model_type} not implemented")
        return model
    ```

    Every new model adds a branch, and the function grows forever. Its job is to load a model,
    not to know the catalogue of available models. Move the catalogue into data (next tab).

=== "Better"

    ```python
    from collections.abc import Callable

    from timm.models.convnext import convnext_tiny
    from timm.models.resnet import resnet50
    from timm.models.vision_transformer import vit_base_patch16_224
    from torch import nn

    # Config name -> (model constructor, extra arguments for that model)
    MODELS: dict[str, tuple[Callable[..., nn.Module], dict[str, int]]] = {
        "resnet50": (resnet50, {}),
        "convnext_tiny": (convnext_tiny, {}),
        "vit_b16_128": (vit_base_patch16_224, {"img_size": 128}),
    }


    def load_model(model_type: str, 
                   num_classes: int, 
                   pretrained: bool = True) -> nn.Module:
        if model_type not in MODELS:
            raise ValueError(
                f"Unknown model {model_type!r}, expected one of {sorted(MODELS)}"
            )
        create_model, extra_args = MODELS[model_type]
        return create_model(pretrained=pretrained, 
                            num_classes=num_classes, 
                            **extra_args)
    ```

    Adding a model is now one line, and the function never changes. It also **fails early**: an
    unknown model stops the run at the start, with a message listing the valid choices, not hours
    into a job.

    The models are imported functions, not strings. A misspelled model is an `ImportError` the
    moment the module loads, and your IDE can jump to each model's code and documentation.

    Imported functions load each model's default pretrained weights. To pick specific weights,
    pass their tag, for example `convnext_tiny(pretrained=True, pretrained_cfg="fb_in22k")`.

    The config names are still strings, repeated wherever you call `load_model` (scripts, tests).
    A typo there only fails at runtime. Define each name once, as a constant (next tab).

=== "Even better"

    ```python
    from collections.abc import Callable

    from timm.models.convnext import convnext_tiny
    from timm.models.resnet import resnet50
    from timm.models.vision_transformer import vit_base_patch16_224
    from torch import nn

    # Config names, imported by scripts and tests instead of retyping the strings
    RESNET50 = "resnet50"
    CONVNEXT_TINY = "convnext_tiny"
    VIT_B16_128 = "vit_b16_128"

    # Config name -> (model constructor, extra arguments for that model)
    MODELS: dict[str, tuple[Callable[..., nn.Module], dict[str, int]]] = {
        RESNET50: (resnet50, {}),
        CONVNEXT_TINY: (convnext_tiny, {}),
        VIT_B16_128: (vit_base_patch16_224, {"img_size": 128}),
    }


    def load_model(model_type: str, 
                   num_classes: int, 
                   pretrained: bool = True) -> nn.Module:
        if model_type not in MODELS:
            raise ValueError(
                f"Unknown model {model_type!r}, expected one of {sorted(MODELS)}"
            )
        create_model, extra_args = MODELS[model_type]
        return create_model(pretrained=pretrained, 
                            num_classes=num_classes, 
                            **extra_args)

    model = load_model(VIT_B16_128, num_classes=10)
    ```

    A typo in `VIT_B16_128` is now caught by your IDE and linter before anything runs. Strings
    read from a config file still go through the check in `load_model`.

    As models grow beyond a few extra arguments (freezing layers, custom heads), the central dict
    gets crowded. A registry solves this (next tab).

=== "Advanced"

    A **registry** lets each model register itself with a decorator, next to its own setup code.
    The [autoregistry](https://autoregistry.readthedocs.io/) library provides one
    (`uv add autoregistry`):

    ```python
    from autoregistry import Registry
    from timm.models.convnext import convnext_tiny
    from timm.models.resnet import resnet50
    from timm.models.vision_transformer import vit_base_patch16_224
    from torch import nn

    # Filled by @MODEL_REGISTRY when the modules defining the models are imported
    MODEL_REGISTRY = Registry()

    RESNET50 = "resnet50"
    CONVNEXT_TINY = "convnext_tiny"
    VIT_B16_128 = "vit_b16_128"


    @MODEL_REGISTRY(name=RESNET50)
    def build_resnet50(num_classes: int, pretrained: bool) -> nn.Module:
        return resnet50(pretrained=pretrained, num_classes=num_classes)


    @MODEL_REGISTRY(name=CONVNEXT_TINY)
    def build_convnext_tiny(num_classes: int, pretrained: bool) -> nn.Module:
        model = convnext_tiny(pretrained=pretrained, num_classes=num_classes)
        # Fine-tune the classifier head only
        for name, parameter in model.named_parameters():
            parameter.requires_grad = name.startswith("head")
        return model


    @MODEL_REGISTRY(name=VIT_B16_128)
    def build_vit_b16_128(num_classes: int, pretrained: bool) -> nn.Module:
        return vit_base_patch16_224(pretrained=pretrained, 
                                    num_classes=num_classes, 
                                    img_size=128)


    def load_model(model_type: str, 
                   num_classes: int, 
                   pretrained: bool = True) -> nn.Module:
        if model_type not in MODEL_REGISTRY:
            raise ValueError(
                f"Unknown model {model_type!r}, "
                f"expected one of {sorted(MODEL_REGISTRY)}"
            )
        return MODEL_REGISTRY[model_type](num_classes=num_classes, 
                                          pretrained=pretrained)


    model = load_model(CONVNEXT_TINY, num_classes=10)
    ```

    Adding a model is now one decorated function, which can live in its own module. `load_model`
    and the registry never change. Registering the same name twice raises a `KeyCollisionError`.
    `timm` itself works this way: its `@register_model` is what makes
    `timm.create_model("resnet50")` work.

    !!! warning "Registration happens on import"

        A model is only in the registry once the module that defines it has been imported. A
        model in a module nobody imports is silently missing, and `load_model` reports it as
        unknown. Import all model modules in one place, such as your package's
        `models/__init__.py`.

    Use a registry when per-model code grows or models are spread across modules. For a handful
    of models with a few arguments each, the dict is simpler.

______________________________________________________________________

## 3. Discoverability

Nested dictionaries force you to remember their structure, or to read the code that builds them.
Describe your parameters with a class instead:

=== "Bad"

    ```python
    learning_rate = config["training"]["optim"]["lr"]
    ```

    A typo here is a `KeyError` at runtime, possibly deep into a cluster job.

=== "Better"

    ```python
    from dataclasses import dataclass

    from torch import nn


    @dataclass(frozen=True)
    class TrainingConfig:
        learning_rate: float = 1e-3
        batch_size: int = 32
        epochs: int = 10


    def train(model: nn.Module, config: TrainingConfig) -> None:
        learning_rate = config.learning_rate
        for epoch in range(config.epochs):
            ...
    ```

    A typo in `config.learning_rate` is caught by your IDE and type checker before anything
    runs.

______________________________________________________________________

With dataclasses (or [Pydantic](https://docs.pydantic.dev/) models) and type hints:

- Your IDE autocompletes `config.` and shows each field's type.
- A type checker (`mypy`) catches typos and wrong types before you run anything.
- Readers understand a function from its signature, without reading its body. Type hints are
    the first layer of documentation.

Pydantic also validates values when loading a YAML or JSON file. The lab templates use it for
their configuration: see [Configuration Management](../templates/config_management.md).

## With coding agents

- **Agents imitate the code they see.** Clear names and consistent conventions give the agent
    good examples to follow. Unreadable code gets more unreadable code.
- **Watch for errors that disappear.** Agents are good at making errors go away, for example
    with `except Exception: pass`, as in the function above. Treat a broad `except` in an agent's
    changes as a bug until proven otherwise.
- **Types and fail-early checks are guardrails.** A type checker, or a `ValueError` on an
    unknown model, gives the agent (and you) an immediate, precise error instead of a silent
    wrong result.
- **Write your conventions down.** Naming rules, where configs live, "use the model constants":
    put them in your project's instruction file, so agents follow them in every session. See
    [Writing Agent Instructions](../coding-agents/writing_agent_instructions.md).

## Questions to ask yourself

- Could a collaborator explain each of your functions in a few minute?
- Does adding a model, dataset or option mean adding a branch to an existing function?
- Can you find every parameter of an experiment without running it?
