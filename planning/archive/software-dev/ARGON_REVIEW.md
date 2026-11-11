# Review of `../../../docs/sections/software-dev` ("Writing Good Code")

**Scope:** Review of [docs/sections/software-dev/](../../../docs/sections/software-dev/index.md) and [planning/software-dev/PLAN.md](PLAN.md) against the goal of introducing advanced software engineering practices to ML researchers.

______________________________________________________________________

## Executive Summary

Overall, the new **Writing Good Code** section is well-conceived, pragmatic, and grounded in the realities of academic ML and geospatial research. The overarching philosophy—*"good enough, on purpose"*, treating code as part of the scientific protocol, and connecting code quality directly to coding agent supervision—is spot on for Masters and PhD researchers.

However, several concrete improvements will significantly strengthen the section across your four criteria:

1. **Accuracy:** A few code blocks have actual Python bugs (e.g., passing two arguments to `ValueError` in `writing_readable_code.md`, which breaks string interpolation; `zarr.open_array` API mismatch; a broken markdown code block around prose; and an misleading claim about `CrossEntropyLoss` returning zero on single-output regression).
2. **Structure & Diátaxis:** The navigation and learning path have a structural inversion (`designing_for_change.md` precedes `writing_readable_code.md`, so readers meet ABCs, SOLID, and Mermaid class diagrams before basic readability and functions), and a few sections promised in `PLAN.md` (notably **specifications as contracts** and the **"read before the talks" framing**) were reduced or omitted.
3. **Relevancy to ML Researchers:** Several core ML failure modes—such as **train/test data leakage during preprocessing**, **random seed/reproducibility pitfalls**, **PyTorch `model.train()` / `model.eval()` state**, and **tensor shape/device assertions**—are either missing or inadvertently violated in the example code itself.
4. **Consistency:** Admonition syntax (`!!! Info` vs `!!! info`), section placement (`Questions to ask yourself` before vs. after `With coding agents`), boilerplate disclaimers, and terminology (`validation` vs. `evaluation`) vary across pages.

______________________________________________________________________

## 1. Accuracy & Technical Issues

### 1.1. Bug in `load_model` ("Advanced" tab) in `writing_readable_code.md`

In [writing_readable_code.md](../../../docs/sections/software-dev/writing_readable_code.md#L247-L251):

```python
        if model_type not in MODEL_REGISTRY:
            raise ValueError(
                f"Unknown model {model_type!r}, ",
                 "expected one of {sorted(MODEL_REGISTRY)}"
            )
```

- **What's wrong:** There is a comma after the first string literal AND the second string literal is missing its `f` prefix. Instead of concatenating into a single formatted string, this passes **two separate arguments** to `ValueError`, and `{sorted(MODEL_REGISTRY)}` is never interpolated—resulting in `ValueError("Unknown model 'foo', ", 'expected one of {sorted(MODEL_REGISTRY)}')`.
- **How to fix:** Remove the comma and add `f` to the second string (matching the `Better` and `Even better` tabs on lines 136–138 and 185–187).

### 1.2. Accidental code fence around prose in `writing_readable_code.md`

In [writing_readable_code.md](../../../docs/sections/software-dev/writing_readable_code.md#L310-L315):

```markdown
______________________________________________________________________

```

A typo in `config.learning_rate` is caught by your IDE and type checker
before anything runs.

```
```

- **What's wrong:** The sentence after the `=== "Better"` tab was accidentally wrapped in triple backticks (```` ``` ````), rendering normal explanatory prose as a monospaced code block outside the tab.
- **How to fix:** Move this sentence inside the `=== "Better"` tab (parallel to line 287 in the `=== "Bad"` tab) and remove the triple backticks.

### 1.3. Inaccurate ML/PyTorch explanation in `patterns/factory.md`

In [patterns/factory.md](../../../docs/sections/software-dev/patterns/factory.md#L60-L62):

> *"A classification model needs a classification loss: pair `nn.CrossEntropyLoss` with a single-output regression model and the loss is always zero. The model trains on nothing, without an error."*

- **What's wrong:** While mathematically true that 1-class cross-entropy is `0.0` *if* all target labels are `0` (`dtype=torch.long`), in practice a regression dataset has continuous `float` targets or values outside `[0, 0]`. Passing continuous float targets to `nn.CrossEntropyLoss()` raises `RuntimeError: expected scalar type Long but found Float`, and passing any integer target `!= 0` when `out_features=1` raises `IndexError: Target ... is out of bounds`.
- **Why it matters:** An ML researcher reading this may find the claim puzzling or test it and get an immediate `RuntimeError`.
- **How to fix:** Either qualify the scenario (e.g., *"with binary `0`/`1` targets or `BCEWithLogitsLoss` vs `CrossEntropyLoss` on 2-class vs 1-logit outputs"*, or pairing `CrossEntropyLoss` with a model that already applies `Softmax` at the end, which silently degrades gradients without raising an error—a classic silent PyTorch bug!).

### 1.4. `zarr.open_array` API usage in `patterns/bridge.md`

In [patterns/bridge.md](../../../docs/sections/software-dev/patterns/bridge.md#L92-L96):

```python
    class ZarrReader(RasterReader):
        def read(self, window: Window) -> np.ndarray:
            array = zarr.open_array(store=self.path, mode="r")
```

- **What's wrong:**
    1. In Zarr v2 (and common usage), the first parameter is `store`, or `zarr.open(self.path, mode="r")` is used. More importantly, opening the Zarr store inside `read()` on **every single `__getitem__` call** re-reads metadata from disk for every patch in every batch. (By contrast, opening a file handle or lazy array once or noting the multiprocessing tradeoff in PyTorch `DataLoader` workers is a key detail in geospatial ML).
    2. Minor: `window.toslices()` returns `(row_slice, col_slice)`. That works for 3D `(bands, rows, cols)` with `array[:, rows, columns]`, which is nice and concise, though worth a brief comment since `Window` is a `rasterio` primitive being used to slice `zarr`.

### 1.5. Missing `model.train()` and `model.eval()` in `howto/refactoring.md`

In [howto/refactoring.md](../../../docs/sections/software-dev/howto/refactoring.md#L156-L168) (and lines 413–425):

```python
    def train(
        self, x_train: torch.Tensor, y_train: torch.Tensor, epochs: int
    ) -> None:
        for _ in range(epochs):
            self.optimizer.zero_grad()
            loss = self.criterion(self.model(x_train), y_train)
            loss.backward()
            self.optimizer.step()

    def evaluate(self, x_test: torch.Tensor, y_test: torch.Tensor) -> float:
        with torch.no_grad():
            return float(self.criterion(self.model(x_test), y_test).item())
```

- **What's wrong:** `ModelTrainer` claims in its docstring: `"""Trains and evaluates any model, with the given loss and optimizer."""` However, `train()` never calls `self.model.train()` and `evaluate()` never calls `self.model.eval()`.
- **Why it matters:** For `nn.Linear` this happens not to matter, but as soon as a researcher swaps in a model with `Dropout` or `BatchNorm` (which the docstring and surrounding text explicitly encourage them to do!), omitting `self.model.train()` and `self.model.eval()` causes a **classic silent ML bug**. Including those two lines costs almost nothing and reinforces best practices.

### 1.6. Missing `random_state` in `train_test_split` in `howto/refactoring.md`

In [howto/refactoring.md](../../../docs/sections/software-dev/howto/refactoring.md#L114-L121) (and lines 388–397):

```python
def preprocess(
    data: pd.DataFrame,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """Splits the data into features and target, then train and test sets."""
    x = torch.tensor(data.drop(columns="target").values, dtype=torch.float32)
    y = torch.tensor(data["target"].values, dtype=torch.float32).view(-1, 1)
    x_train, x_test, y_train, y_test = train_test_split(x, y, test_size=0.2)
    return x_train, x_test, y_train, y_test
```

- **What's wrong:** `train_test_split` is called without `random_state`. Every call to `preprocess(data)` produces a different random split!
- **Why it matters:** [testing_research_code.md](../../../docs/sections/software-dev/testing_research_code.md#L60-L61) explicitly states: *"Good tests are quick, automated and reproducible: same result on every run, no dependence on random seeds"*. Yet in `howto/refactoring.md`, the refactored `preprocess()` is non-deterministic by default.

### 1.7. Grammatical, Typo, and Formatting Issues Across Pages

- [index.md](../../../docs/sections/software-dev/index.md#L31): *"Continously"* → *"Continuously"*.
- [index.md](../../../docs/sections/software-dev/index.md#L36): *"Review by a more experienced developers/researchers"* → *"Review by a more experienced developer or researcher"* (as in `howto/code_review.md`).
- [why_code_quality_matters.md](../../../docs/sections/software-dev/why_code_quality_matters.md#L99): *"turns into core foundation"* → *"turns into the core foundation"*.
- [why_code_quality_matters.md](../../../docs/sections/software-dev/why_code_quality_matters.md#L139): *"A research project needs it ?"* (extra space before `?`) and *"until it's scope"* → *"until its scope"*.
- [designing_for_change.md](../../../docs/sections/software-dev/designing_for_change.md#L170): *"- Each modification"* → lowercase *"each modification"* after dash.
- [designing_for_change.md](../../../docs/sections/software-dev/designing_for_change.md#L275): *"is single new class"* → *"is a single new class"*.
- [writing_readable_code.md](../../../docs/sections/software-dev/writing_readable_code.md#L343): *"in a few minute?"* → *"in a few minutes?"*.
- [testing_research_code.md](../../../docs/sections/software-dev/testing_research_code.md#L74): *"for applied use cases (or even production concern)."* → *"for applied use cases (or production systems)."*
- [testing_research_code.md](../../../docs/sections/software-dev/testing_research_code.md#L94): *"If your preprocessing silently produced wrong values, how long will it take until you noticed?"* → tense mismatch (*"would it take until you noticed?"*).
- [howto/first_tests.md](../../../docs/sections/software-dev/howto/first_tests.md#L50): *"Create `src/core/preprocessing.py`, with two functions:"* — the code block immediately below actually defines **three** functions (`read_data`, `normalize`, `prepare_dataset`).

______________________________________________________________________

## 2. Structure, Flow & Alignment with `PLAN.md`

### 2.1. Learning Path Ordering: `writing_readable_code.md` Should Come Before `designing_for_change.md`

Currently, the reading order in [SUMMARY.md](../../../docs/SUMMARY.md#L18-L21) and [PLAN.md](PLAN.md#L94-L96) is:

1. `why_code_quality_matters.md`
2. `designing_for_change.md` (SOLID, ABCs, Polymorphism, Composition vs. Inheritance, Dependency Injection, Mermaid class diagrams)
3. `writing_readable_code.md` (Variable naming, nesting, functions, `if/elif` -> dict -> registry, dataclasses, type hints)
4. `design_patterns.md`

- **Why this is a problem:**
    - **Pedagogical jump:** For ML researchers with no formal SE training, jumping straight from *"Why code quality matters"* into **SOLID principles, Abstract Base Classes (`ABC`), Liskov Substitution, Dependency Inversion, and UML class diagrams** in Page 2—before talking about readable function names, nesting, type hints, and dataclasses in Page 3—is jarring.
    - **Continuity into Design Patterns:** `designing_for_change.md` introduces `DataSource(ABC)` and `Trainer(model=..., preprocessing=..., logger=..., metric=...)`, which are literally the **Strategy** and **Bridge/Composition** patterns. Right now, the reader sees SOLID + ABCs in Page 2, detours into basic readability and `if/elif` dictionaries in Page 3, and then returns to OOP and `DataSource(ABC)` in Pages 4–5 (`design_patterns.md` and `patterns/strategy.md`).
    - Furthermore, `writing_readable_code.md` ends its `Complexity` progression with the dictionary/registry factory (`load_model`), which connects naturally to `patterns/factory.md`.
- **Recommendation:** Swap Page 2 and Page 3 (`why_code_quality_matters` → `writing_readable_code` → `designing_for_change` → `design_patterns` → `patterns/`). This creates a smooth ramp from **function/module-level clarity** (naming, nesting, type hints, dataclasses) to **multi-component architecture** (SOLID, DI, composition) to **design patterns**.

### 2.2. Missing Content Planned in `PLAN.md`

Comparing [PLAN.md](PLAN.md) against the actual pages reveals a few gaps where planned topics were dropped or only mentioned in passing:

1. **Specifications as contracts (`designing_for_change.md`):**
    - `PLAN.md` (line 95) and the `description` front matter of [designing_for_change.md](../../docs/sections/software-dev/designing_for_change.md#L2) explicitly state: `description: SOLID principles, dependency injection and specifications, with ML examples.`
    - However, **there is no section on specifications in the main body of `designing_for_change.md`**! Specifications are only mentioned in the final bullet of `## With coding agents` (lines 280–285).
    - **Why it matters:** For ML researchers, defining specifications/contracts (input/output tensor shapes, units, coordinate reference systems, data ranges, invariants in docstrings/types) is one of the highest-leverage habits they can learn—both for human collaboration and for coding agents.
2. **"Read before the talks" framing (`index.md`):**
    - `PLAN.md` (line 93) specifies that `index.md` should include the *"read before the talks"* note (or context on how this section relates to the lab's tech talks), and `PLAN.md` (line 44) specifies *"Per-page 'Further reading' with the deck links"*. Neither appears in the pages (though omitting internal Google Drive deck links may have been an intentional change, the front matter of `designing_for_change.md` still advertises specifications when the section isn't there).
3. **`howto/index.md` is completely bare:**
    - [howto/index.md](../../../docs/sections/software-dev/howto/index.md) has no front matter `description:` and no introductory sentence. Because it lacks a `description:` field in front matter, on the parent [software-dev/index.md](../../../docs/sections/software-dev/index.md) page, every bullet has a description *except* the last one:
        - `- [Refactoring Research Code](refactoring_research_code.md): why and when to refactor, and how to do it safely.`
        - `- [How-to and guides](howto/index.md)` *(no description!)*
    - **How to fix:** Add `description: step-by-step tutorials and guides for testing, refactoring and code review.` to `../../../docs/sections/software-dev/howto/index.md` (and consider doing the same for `clusters/howto/index.md` and `python/howto/index.md`).

### 2.3. Duplication Between `designing_for_change.md` and `patterns/strategy.md`

- [designing_for_change.md](../../../docs/sections/software-dev/designing_for_change.md#L71-L129) and [patterns/strategy.md](../../../docs/sections/software-dev/patterns/strategy.md#L15-L60) use the **exact same `Trainer` + `DataSource(ABC)` + `Hdf5Source` / `GeoTiffSource` diagram and code**.
- While cross-referencing a familiar example helps reduce cognitive load, having `strategy.md` repeat the same diagram and `DataSource` ABC makes the Strategy pattern feel indistinguishable from basic SOLID.
- **Recommendation:** In `strategy.md`, briefly reference `DataSource` from `designing_for_change.md`, and make the primary class-based Strategy example something with **algorithmic/behavioral state** in ML—for example, a **Patch/Tile Normalizer** (e.g., `PerTileNormalizer` vs. `GlobalStatsNormalizer(mean, std)` vs. `PercentileClipNormalizer(low, high)`) or a **Missing Data Imputer** or **Loss Function Strategy**. That also makes the contrast with the stateless `Normalizer = Callable[[np.ndarray], np.ndarray]` section on the same page much clearer!

______________________________________________________________________

## 3. Relevancy to ML Researchers

The section does a very good job avoiding generic enterprise Java examples (like `Animal` / `Dog` / `Cat` or `Shape` / `Circle` / `Square`) and instead uses `timm`, `torch`, `rasterio`, `zarr`, and NetCDF (`.nc`). Still, for an audience of **MSc/PhD ML researchers**, several high-impact ML-specific nuances should be sharpened:

### 3.1. Address Stateful Preprocessing & Data Leakage in `howto/refactoring.md` and `howto/first_tests.md`

- In [howto/first_tests.md](../../../docs/sections/software-dev/howto/first_tests.md#L63-L69), `normalize(values)` computes `min(values)` and `max(values)` on the input list itself.
- In [howto/refactoring.md](../../../docs/sections/software-dev/howto/refactoring.md#L114-L121), `preprocess(data)` converts the whole dataframe to tensors and splits it.
- **Why it matters for ML researchers:** One of the most common scientific bugs in ML research code is **computing normalization statistics (`min`/`max` or `mean`/`std`) on the whole dataset before splitting**, or normalizing the test set using the test set's own `min`/`max` instead of the training set's statistics.
- Adding a 2-sentence `!!! warning` or note in `testing_research_code.md` or `howto/refactoring.md` about testing that preprocessing statistics are fit *only* on `train` and applied to `val`/`test` would immediately resonate with ML researchers and reinforce *why* code structure affects scientific validity.

### 3.2. Overfit-One-Batch Test & Shape/Gradient Checks in `testing_research_code.md`

- [testing_research_code.md](../../../docs/sections/software-dev/testing_research_code.md#L76-L84) lists what to test in ML code, and [howto/refactoring.md](../../../docs/sections/software-dev/howto/refactoring.md#L489-L504) has a great `test_trainer_reduces_the_loss()` test.
- **What could be improved:**
    - Explicitly name the **"overfit a single batch" test** and **"gradient flow / non-zero gradient check"** in `testing_research_code.md`. In ML research, checking that a model can drive loss down on 1 tiny synthetic batch in 10–20 steps (and that all trainable parameters receive non-`None`, non-zero gradients) catches broken loss functions, detached computation graphs, wrong learning rates, and frozen-layer bugs (`requires_grad` typos like the one in `writing_readable_code.md` line 233).
    - Mention **shape typing / assertions** (`einops` or explicit `assert tensor.shape == (B, C, H, W)` at boundary points).

### 3.3. Terminology: "Tests vs. Validation" in `testing_research_code.md`

- In [testing_research_code.md](../../../docs/sections/software-dev/testing_research_code.md#L63-L70), there is a comparison table between **Tests** and **Validation** (meaning *runtime input validation / sanity checks*).
- **Why it can confuse ML readers:** In ML, "validation" almost universally means the **validation split / validation loop** (`val_loss`), which is discussed in the very next paragraph (`## What to test in ML code` — *"Checking its accuracy is evaluation..."*).
- **How to fix:** Rename "Validation" in that table to **"Runtime validation (input checks)"** or **"Runtime checks"**, and explicitly note the distinction from ML model validation on a held-out set.

### 3.4. Clarify When to Use Functions vs. Classes in `howto/refactoring.md`

- In [howto/refactoring.md](../../../docs/sections/software-dev/howto/refactoring.md#L207-L234), `DataProcessorAndTrainer` is refactored into `preprocess()` (a function), `ModelTrainer` (a class), and `Experiment` (a class with `__init__` + a single method `run()`).
- **Constructive critique:** A class that only has `__init__` and a single `run()` method (`Experiment`) is often pointed out in Python best practices (including the ArjanCodes videos linked in `python_programming_resources.md`!) as a class that could simply be a function `run_experiment(...)`, *unless* it needs to hold state or satisfy an interface.
- Either turn `run_experiment(...)` into a function (which also shows researchers they don't need to wrap everything in a class!), or add a sentence explaining *why* `Experiment` is a class here (e.g., to hold experiment state, log artifacts, or be instantiated from a config object).

### 3.5. Connecting `patterns/factory.md` and `writing_readable_code.md` to Hydra / Pydantic Configs

- The lab templates use **Pydantic** and **Hydra-style YAML configs** ([config_management.md](../../../docs/sections/templates/config_management.md)).
- In [writing_readable_code.md](../../../docs/sections/software-dev/writing_readable_code.md#L169-L178) and [patterns/factory.md](../../../docs/sections/software-dev/patterns/factory.md#L25-L34), the examples recommend module-level string constants (`RESNET50 = "resnet50"`, `ADAM = "adam"`).
- **What could be improved:**
    1. Mention `enum.StrEnum` (standard in Python 3.11+) or `typing.Literal["resnet50", "convnext_tiny", "vit_b16_128"]`. Unlike bare string constants (`model_type: str`), a `StrEnum` or `Literal` allows **both** Pydantic (when parsing YAML configs!) and `mypy` (when calling `load_model` in code) to reject invalid strings automatically!
    2. Briefly note how Factory/Registry relates to Hydra's `_target_` instantiation or the lab template's `ExperimentConfig`, so students using `lab-uv-template` know how the two connect.

______________________________________________________________________

## 4. Consistency & Polish

### 4.1. Section Ordering at the Bottom of Pages

`PLAN.md` (line 71) states:

> *"Format: each page ends (before 'Questions to ask yourself') with a short 'With coding agents' section... Principle first, agents second, so the page still reads without agents."*

However, the actual pages are inconsistent:

- **Has `Questions to ask yourself` BEFORE `With coding agents` (as an `!!! Info` box):**
    - `why_code_quality_matters.md` (placed in the middle of the page at line 42!)
    - `designing_for_change.md` (line 262, before `With coding agents`)
    - `testing_research_code.md` (placed in the middle of the page at line 92!)
    - `refactoring_research_code.md` (line 90, before `With coding agents`)
    - `howto/code_review.md` (line 76, before `With coding agents`)
- **Has `Questions to ask yourself` AFTER `With coding agents` (as a `##` heading, not an admonition):**
    - `writing_readable_code.md` (line 341, as `## Questions to ask yourself`)
    - `design_patterns.md` (line 94, as `## Questions to ask yourself`)

**Recommendation:** Standardize across all pages—always use `!!! info "Questions to ask yourself"` (matching `coding-agents/VISUAL_TREATMENT.md` rule: *"!!! info 'Questions to ask yourself' for self-check lists"*) and place it consistently (either right before `## With coding agents` or right before `## Further reading`).

### 4.2. Admonition Type Casing and Titles

Across `../../../docs/sections/software-dev`, admonition syntax varies between lowercase and capitalized types and titles:

- `!!! info` vs `!!! Info` vs `!!! Warning "Notice"` vs `!!! warning "Warning!"` vs `!!! Tip`
- While Python-Markdown/Material is case-insensitive for admonition types (`info` vs `Info`), the rest of the repository (`coding-agents/`, `python/`) uses lowercase `!!! info`, `!!! warning`, `!!! tip`.
- Also, `!!! warning "Warning!"` (in `why_code_quality_matters.md` line 95 and `testing_research_code.md` line 150) has a redundant `"Warning!"` title—either give it a descriptive title (like `!!! warning "High coverage does not mean good tests"` and `!!! warning "Nothing is more permanent than a temporary hack"`) or omit the title so it defaults to `Warning`.

### 4.3. Repetitive "Naive Implementation" Disclaimer Box

Four pages (`index.md`, `designing_for_change.md`, `writing_readable_code.md`, `howto/refactoring.md`) repeat the exact same warning box near the top:

```markdown
!!! Warning "Notice"

    Examples in this section are naive implementations for demonstration purposes only.
```

Meanwhile, `patterns/*.md` and `howto/first_tests.md` (which also have simplified examples) do not have it.

- **Recommendation:** Keep this notice once on `software-dev/index.md` (or fold it naturally into a sentence there) and remove the repetitive yellow warning banner from the top of the individual content pages so readers aren't conditioned to ignore `!!! warning` boxes.

______________________________________________________________________

## Summary of Recommended Actions (Prioritized)

| Priority                  | File(s)                                            | Action                                                                                                                                                                            |
| :------------------------ | :------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **P0 (Bug)**              | `writing_readable_code.md`                         | Fix `raise ValueError(f"...", "...")` comma/missing `f` bug on lines 248–251; remove accidental code fence around prose on lines 312–315.                                         |
| **P0 (Accuracy)**         | `patterns/factory.md`                              | Fix inaccurate explanation of `CrossEntropyLoss` + 1-output regression model silently giving 0 loss without error (lines 60–62).                                                  |
| **P1 (ML Best Practice)** | `howto/refactoring.md`                             | Add `self.model.train()` and `self.model.eval()` to `ModelTrainer`; pass `random_state` to `train_test_split` in `preprocess()`.                                                  |
| **P1 (Structure)**        | `SUMMARY.md`, `PLAN.md`                            | Swap `designing_for_change.md` and `writing_readable_code.md` so readability/complexity/dataclasses precede SOLID/ABCs/DI.                                                        |
| **P1 (Missing Content)**  | `designing_for_change.md`, `howto/index.md`        | Add a short "Specifications as contracts" subsection in `designing_for_change.md` (matching its front matter and `PLAN.md`); add front matter `description:` to `howto/index.md`. |
| **P2 (Pedagogy)**         | `patterns/strategy.md`, `writing_readable_code.md` | Differentiate `strategy.md`'s primary class example from `designing_for_change.md`; mention `StrEnum` / `Literal` for config keys alongside string constants.                     |
| **P2 (Consistency)**      | All `software-dev/*.md`                            | Fix typos; standardize `!!! info "Questions to ask yourself"` placement and formatting; replace redundant `!!! Warning "Notice"` banners and `!!! warning "Warning!"` titles.     |
