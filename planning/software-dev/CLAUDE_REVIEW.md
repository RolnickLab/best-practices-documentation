# Review of `docs/sections/software-dev/` ("Writing Good Code")

**Reviewer:** Claude. Read all 16 pages, `planning/software-dev/PLAN.md`, `ARGON_REVIEW.md` and `CAIRN_REVIEW.md`.

**Method:** Disputed technical claims were checked by execution, not by reasoning: torch 2.2.1, 2.6.0, 2.8.0 and 2.10.0 (CPU), timm 1.0.22 source, pytest. The tutorial's failure output and the refactoring example's determinism were run. Talks were not consulted.

**Goal under review:** an intro to advanced software practices for ML researchers.

## Verdict

Good section, close to publishable. The examples are real ML and geospatial code, the "good enough, on purpose" framing fits the audience, and the agents material is placed after the principle on each page, so the pages still read without it. The tutorial runs, and its failure output matches pytest exactly.

Both earlier reviews reached their technical conclusions by reasoning, not by running code, and two of their P0/P2 fixes would make correct content wrong (section 1). The most important finding neither review made: the refactoring guide's safety net cannot detect a behavior change (A1). This is the root cause behind the "missing `random_state`" nit both reviews raised.

## 1. Corrections to the earlier reviews (verified)

| Claim                                                                                                                                      | Status                          | Evidence                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| ------------------------------------------------------------------------------------------------------------------------------------------ | ------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Argon 1.3 / Cairn A3 (P0): the `CrossEntropyLoss` "loss is always zero" claim in `patterns/factory.md:60-62` is wrong                      | **Wrong. The page is correct.** | Since torch 1.10, float targets with the same shape as the logits are read as class probabilities. With one output, `log_softmax` is 0, so the loss is exactly 0 and the gradient is exactly 0. Ran on torch 2.2.1, 2.6.0, 2.8.0 and 2.10.0: `nn.Linear(4, 1)` + `CrossEntropyLoss` + float targets `(16, 1)` gives `loss -0.0, grad norm 0.0`, no error, on every version. Regression targets are usually shaped `(N, 1)`, as in `howto/refactoring.md:38`. The reviews tested `(N,)` targets, which do raise. Fix: keep the example and add "with targets shaped `(N, 1)`". Do **not** replace it with the double-softmax example. |
| Cairn A8: `convnext_tiny(pretrained=True, pretrained_cfg="fb_in22k")` likely raises                                                        | **Wrong.**                      | `timm/models/_builder.py::resolve_pretrained_cfg` accepts \`pretrained_cfg: str                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| Argon 1.4 / Cairn A7: open the Zarr store once in `__init__`                                                                               | **Incomplete advice.**          | Opening per `read()` is the usual worker-safe pattern for **rasterio**: dataset handles cannot be pickled and are unsafe to share across forked `DataLoader` workers. Moving the GeoTIFF open to `__init__` breaks `num_workers > 0`. Zarr can open once, but the two readers should follow one documented rule. Fix: a one-line comment on the per-call open in both readers ("opened per read so each DataLoader worker gets its own handle").                                                                                                                                                                                     |
| Cairn A1 / Argon 1.1 `ValueError` bug, A2 trapped prose, A6 `GridSampler` coverage (228 px band missed: last patch ends at 10752 of 10980) | Confirmed                       | Checked by computation.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| Argon 3.1: the examples risk train/test leakage                                                                                            | Overstated                      | No example normalizes before splitting. `preprocess()` in the refactoring guide only splits. A leakage bullet on the testing page is still worth adding, as content, not as a bug fix.                                                                                                                                                                                                                                                                                                                                                                                                                                               |

## 2. Accuracy (new findings)

**A1. The refactoring safety net cannot catch a behavior change.** `howto/refactoring.md:84-97, 290-312`. The test only checks `isfinite(loss)` and that the file exists. A refactor that swaps the train and test sets, drops the optimizer step or changes the split still passes. The test cannot pin a value, because the split and the init are unseeded. Ran the original class twice on the same data: test losses 1.417 and 1.123. Seeded with `torch.manual_seed(0)` and `random_state` fixed: 4.1817 both times. The page then concludes "the refactor kept the behavior the test protects", which is true but protects almost nothing.

Fix: seed the split (`random_state=SEED`) and the model init, record the loss from the original class, and assert `loss == pytest.approx(RECORDED_LOSS)` before and after. This is the textbook characterization test. It also answers a question the section raises but never answers: the index ("behaviors that are not allowed to change") and the testing page's "How do you protect them?" have no technique behind them. Name the technique ("characterization" or "regression" test) on `testing_research_code.md`.

**A2. The "Better" tab silently changes the pretrained weights.** `writing_readable_code.md:92-104` vs `:119-128`. "Bad" loads `convnext_tiny_in22k` (alias of `.fb_in22k`) and `vit_base_patch16_224_in21k` (alias of `.augreg_in21k`). "Better" calls the default tags, which are different weights (for ViT: `augreg2_in21k_ft_in1k`). The rewrite changes results on a section whose thesis is that restructuring must not. Fix: carry the tags in the extra args (`{"pretrained_cfg": "fb_in22k"}`) and widen the type to `dict[str, Any]`, or make "Bad" use the default weights too.

**A3. Bridge is defined differently from the source the page links.** `patterns/bridge.md:11-13`: "A third class, the bridge, holds one member of each family." In GoF and on refactoring.guru (linked at the bottom), one dimension stays the *abstraction* hierarchy (for example, a dataset subclass per sampling method), and it holds a reference to the other, the *implementation* (the reader). The "bridge" is that reference, not a third class. The page's design is two injected strategies, which is better Python, but readers who follow the link will not recognize it. Fix: one sentence saying the book version keeps one family as subclasses, and both are injected here because it is simpler.

**A4. Pattern names do not match the linked references.**

- `patterns/factory.md:13` "Functional factory" links to **Factory Method**, which is a method that subclasses override, not a dict lookup. The usual name for the dict version is "simple factory".
- `design_patterns.md:38` files Pipeline under GoF "Behavioral". Pipeline is not a GoF pattern: it is the Pipes and Filters architectural pattern. `pipeline.md:83` calls the `for` loop the Iterator pattern, which is a stretch.

Fix: name them accurately in one clause each. The lesson does not change.

**A5. The SOLID table gets Interface segregation wrong.** `designing_for_change.md:31`: "Many small, specialized classes over one big", with "several focused training classes" as the example. That is single responsibility again. ISP is about **interfaces**: no class should be forced to depend on methods it does not use. Example: a `Logger` interface should not force a CSV logger to implement `log_image()`. The composition bullet at `:185-186` repeats the confusion, and "composition embodies all of the SOLID principles" (`:178`) is an overclaim: composition makes the principles easy to follow, it does not embody them.

**A6. Smaller inaccuracies.**

- `bridge.md:192`: "Python refuses to create a subclass without its abstract method". It refuses to *instantiate* one; defining the subclass works. `strategy.md:92` states it correctly.
- `writing_readable_code.md:74`: "Linters such as `ruff` flag several of these". True only with rule sets beyond ruff's defaults (`B006`, `S307`, `BLE001`/`S110`, `PLW0603`, `C901`). Say so, or readers run a default ruff, see nothing, and conclude the code is fine.
- `testing_research_code.md:61`: "no dependence on random seeds" reads as "avoid randomness". Mean: "fixed seeds, no unseeded randomness".
- `refactoring_research_code.md:7`: "without (hopefully) changing what it does". Refactoring is behavior-preserving by definition, and the same page's agents section says so firmly. Drop "(hopefully)": the tests are what make it true.
- `factory.md:58-128`: the abstract factory example (two objects, no setup logic) is exactly the case its own "When not to use it" says a dict of pairs handles. Acknowledge it in one sentence ("deliberately small; the factory pays off once each task also needs its own metrics, head or data transforms").

## 3. Structure

**S1. Page order: agree with both reviews on swapping pages 2 and 3, and go one step further: put Testing before Patterns.** The current path runs readers through Design Patterns plus four reference pages before reaching Testing. Testing is the highest-yield page for this audience, the index ranks it among its five principles, and refactoring depends on tests, not on patterns. The plan also says patterns are revisited in the talks. Suggested order: why, readable, designing for change, testing, refactoring, design patterns, catalog, how-tos. Update `SUMMARY.md` and `PLAN.md` together (no plan drift).

**S2. Specifications are promised and missing** (agree with both). This is the biggest content gap for "advanced practices for ML researchers". The new section should cover contracts at component boundaries (shape, dtype, units, CRS, value range), stated in type hints and docstrings and checked at runtime. It merges three loose ends: Cairn R4 (shape assertions), the Tests vs Validation table, and the spec bullet in "With coding agents", which currently has no principle to attach to.

**S3. Two different `Trainer` classes on one page** (Cairn S5): confirmed, `designing_for_change.md:117` vs `:234`.

**S4. `Experiment` is a class with `__init__` and one method** (agree with Argon 3.4). `designing_for_change.md:163` already says orchestration is fine as a function, and `design_patterns.md:85` tells readers to "ask before adding a class". A `run_experiment(...)` function is shorter and practices what the section teaches. If it stays a class, say why.

**S5. Diátaxis labels.** `howto/refactoring.md` follows a supplied toy class from start to finish, which is a tutorial in structure, while `howto/first_tests.md` is a tutorial titled "How to". The plan accepts this mix. Low priority, but the `howto/index.md` intro (which is missing anyway) should say that the folder holds both.

**S6. Duplicated `DataSource` example between page 2 and Strategy:** keep it. Continuity is a feature. Cut only the repeated diagram (agree with Cairn, not Argon's new normalizer example).

## 4. Relevancy

The section covers intermediate practice well. Measured against "intro to *advanced* practices", it has gaps. Ranked by value for ML researchers, with the smallest fix for each:

1. **Contracts and specifications:** S2.
2. **Regression/characterization tests and seeding:** A1. One technique, one page edit, and the refactoring guide shows it.
3. **Automated checks on every PR (CI):** zero mentions in this section or in `templates/`. `howto/code_review.md` stops at local pre-commit. One paragraph and a link to the template's workflow, if one exists.
4. **Named ML checks:** overfit one batch, and gradients that are non-`None` and non-zero (agree with Argon 3.2 and Cairn R2). `howto/refactoring.md:489` already does the first without naming it.
5. **`model.train()` / `model.eval()`** in `ModelTrainer` (agree with both). Note that `evaluate()` runs before `train()` in the step 4 test, so `train()` must call `model.train()` itself.

Not recommended here: logging, experiment tracking and profiling belong in templates or later pages. Adding them would turn this section into a catalogue.

Further reading relevance: `why_code_quality_matters.md:164-167` lists *Designing Data-Intensive Applications* (distributed data systems, no description) and an MLOps career blog post. Neither supports the page's argument at this level. Drop them, or say why they are there.

## 5. Consistency

- **Code formatting:** `writing_readable_code.md` (all four tabs) and `howto/first_tests.md:55-79` are not ruff-formatted. They use aligned hanging arguments, trailing whitespace (20 lines, from `grep ' +$'`), single blank lines between functions, and a docstring without a period. Every other page is formatted. The section teaches that "formatters make all the code look the same" (`howto/code_review.md:15`). Run `ruff format` over the extracted blocks.
- "catalogue" (`writing_readable_code.md:112`) vs "catalog" (nav, `design_patterns.md`, `patterns/index.md`).
- Admonitions, the self-check box position, the repeated "Notice" banner, the bare `howto/index.md` and the typos: agree with Cairn C1-C3 and S4. Two of Cairn's C3 rows are not issues (L277 and L18) and can be skipped. Admonition casing renders identically, so it is the lowest priority.
- The plan says the index states the audience (`PLAN.md:14, 93`). It does not. One sentence fixes it.

## 6. Priority

| Priority | Change                                                                                                                  | Where                                              |
| -------- | ----------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------- |
| P0       | Fix the `ValueError` two-argument bug, release the trapped prose                                                        | `writing_readable_code.md:248-251, 312-315`        |
| P0       | Do **not** apply the earlier reviews' `CrossEntropyLoss` rewrite; add "targets shaped `(N, 1)`"                         | `patterns/factory.md:60-62`                        |
| P1       | Seed and pin the safety net (characterization test); add `model.train()`/`eval()`                                       | `howto/refactoring.md`                             |
| P1       | Keep the same weights across tabs                                                                                       | `writing_readable_code.md:119-128`                 |
| P1       | Add a specifications/contracts section                                                                                  | `designing_for_change.md`                          |
| P1       | Reorder: readable before design, testing before patterns                                                                | `SUMMARY.md`, `PLAN.md`                            |
| P1       | Fix `GridSampler` coverage or its docstring; comment the per-call open                                                  | `patterns/bridge.md`                               |
| P2       | Fix the ISP definition, Bridge wording, pattern names, abstract-instantiation wording, ruff rule caveat                 | sections 2 A3-A6                                   |
| P2       | Name regression tests, overfit-one-batch and gradient checks; rename "Validation" to "Runtime checks"; one CI paragraph | `testing_research_code.md`, `howto/code_review.md` |
| P2       | Reconcile the two `Trainer` classes; consider `run_experiment()`                                                        | `designing_for_change.md`, `howto/refactoring.md`  |
| P3       | ruff-format the code blocks, typos, admonitions, `howto/index.md`, Further reading cleanup, audience sentence           | all                                                |
| P3       | Record in `PLAN.md` the decisions on deck links and the talks note                                                      | `PLAN.md`                                          |
