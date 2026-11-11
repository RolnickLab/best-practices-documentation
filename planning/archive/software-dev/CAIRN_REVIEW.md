# Review of `../../../docs/sections/software-dev` ("Writing Good Code")

**Reviewer:** Cairn (independent review; `ARGON_REVIEW.md` read after drafting findings, cross-references added below).

**Method:** Read all 16 pages and `PLAN.md`; checked the talks' absence is not a problem (content judged on its own); ran `properdocs build` (clean, no broken links or anchors); verified the `autoregistry` API claims against its documentation; verified Python/PyTorch behavior claims by reasoning against the APIs. The page presentations were not available, and none of the findings depend on them.

**Goal under review:** an intro to advanced software practices for ML researchers (Masters/PhD, no formal SE training).

______________________________________________________________________

## Verdict

Strong section. The pedagogy is right for the audience: ML/geospatial examples instead of `Animal`/`Dog`, "good enough is a valid target" framing, principles-before-agents with agents woven in at the end of each page, a coherent learning path from motivation to practice, and tutorial/how-to pages that actually run. The Diátaxis split is mostly respected. This is close to publishable; the issues below are fixes, not rewrites.

Four problem classes, in priority order:

1. **Two real code bugs** and one inaccurate technical claim undermine trust in examples that are meant to be copy-pasteable.
2. **Two promised content blocks are missing** (specifications as contracts; the "read before the talks" framing), and the plan's own page order fights the section's learning curve.
3. **The example code occasionally violates the section's own ML advice** (non-reproducible split, missing `train()`/`eval()`, silent-loss claim that does not reproduce, a sampler that misses part of the image).
4. **Formatting conventions drift** within the section: admonition casing, self-check box placement, repeated disclaimer banners.

______________________________________________________________________

## 1. Accuracy

### A1. Real bug: broken `ValueError` in the "Advanced" registry tab (confirms Argon 1.1)

`writing_readable_code.md` L248-251:

```python
raise ValueError(
    f"Unknown model {model_type!r}, ",
     "expected one of {sorted(MODEL_REGISTRY)}"
)
```

Two arguments are passed and the second string never interpolates: it is missing its `f` prefix and the comma should not be there. The example is otherwise identical to the correct version in the "Better" (L136-138) and "Even better" (L185-187) tabs, so this is a copy-paste regression. A page that teaches "fail early with a precise message" must not itself produce a garbled one. Fix: match the earlier tabs.

### A2. Real bug: prose trapped in a code fence (confirms Argon 1.2)

`writing_readable_code.md` L310-315: the sentence explaining *why* the dataclass version is better sits in a stray triple-backtick block outside the `=== "Better"` tab, and the tab itself ends with no explanation. Every other tab in the section ends with prose inside the tab explaining what the next tab fixes. This one renders as a floating monospace block. Fix: move the sentence inside the tab, remove the fences.

### A3. Inaccurate ML claim: "the loss is always zero" (confirms Argon 1.3)

`patterns/factory.md` L60-62 claims pairing `nn.CrossEntropyLoss` with a single-output regression model "trains on nothing, without an error". It does not silently return zero in practice: continuous float targets raise `RuntimeError: expected scalar type Long but found Float`, and integer targets other than `0` raise an out-of-bounds `IndexError`. Zero loss is the degenerate all-labels-are-class-0 case only.

Better silent failure for the same pedagogical point, and a genuine classic: pairing `CrossEntropyLoss` with a model that already ends in `Softmax`. `CrossEntropyLoss` composes `LogSoftmax` + NLL, so double-softmax compresses the gradient toward zero without raising anything. That is a true silent bug and keeps the "the objects must be a matching family" argument intact.

### A4. Silent bug risk in the refactoring worked example (confirms Argon 1.5)

`howto/refactoring.md`: `ModelTrainer.train()` (L156-163) and `evaluate()` (L165-167, repeated in the "After" tab L413-424) never call `self.model.train()` / `self.model.eval()`, while the docstring promises "Trains and evaluates **any** model". Harmless for `nn.Linear`, silently wrong for `Dropout`/`BatchNorm`, which the surrounding text explicitly invites readers to swap in. The fix costs two lines in a guide whose whole thesis is that structure protects results.

### A5. Non-reproducible split in the refactoring worked example (confirms Argon 1.6)

`train_test_split(x, y, test_size=0.2)` at L120 and L394-396 has no `random_state`, so `preprocess()` returns a different split every call. `testing_research_code.md` L60-61 defines good tests as "same result on every run". The example pages contradict the section's own standard two pages later, which is exactly the kind of inconsistency a reader will absorb. Add `random_state=SEED`.

### A6. New finding Argon missed: `GridSampler` does not cover the whole image

`patterns/bridge.md` L109-125: the docstring says "Covers the whole image, patch after patch: for inference." With `last_offset = image_size - patch_size` and stride equal to `patch_size`, offsets run `0..10496` for the module constants (`TILE_SIZE=10980`, `PATCH_SIZE=256`), so the last patch ends at 10752 and a 228-pixel band on the bottom and right is never read. For an *inference* sampler, dropped coverage is a wrong-result bug, and this is a geospatial lab where tiles rarely divide evenly. Either cover the remainder (clamp the last window) or reword the docstring and add a one-line note that real grid samplers must handle the remainder (TorchGeo's samplers do).

### A7. `zarr.open_array` in the Bridge example (confirms Argon 1.4, with one correction)

`patterns/bridge.md` L92-96: opening the store inside `read()` re-reads metadata on every patch of every batch, a real performance trap for the exact workload this lab runs (patched Sentinel-2 tiles in a `DataLoader`). Open the array once in `__init__`, and ideally note the `DataLoader` worker/fork caveat in one sentence. Correction to Argon: `zarr.open_array(store=self.path, mode="r")` does work in both Zarr v2 and v3 (deprecated alias in v3), so the API call itself is not wrong; the per-call open is.

### A8. Likely wrong timm detail: `pretrained_cfg="fb_in22k"`

`writing_readable_code.md` L152-153 tells readers to pass `convnext_tiny(pretrained=True, pretrained_cfg="fb_in22k")`. In timm, `pretrained_cfg` expects a config object or dict; selecting a weight variant by string is done through the dotted model name (`timm.create_model("convnext_tiny.fb_in22k", ...)`) or `pretrained_cfg_overlay`. As written this will likely raise rather than load weights. This is advice given as a confident aside in a "Better" example. Verify against the installed timm and rewrite to the dotted-name form, which is also shorter.

### A9. Verified correct (worth knowing what not to touch)

- The autoregistry progression ("Advanced" tab) is accurate: `Registry()` used as a decorator, the `name=` override, `KeyCollisionError` on re-registration, and dict-style lookup all match the library's documented behavior. The "registration happens on import" warning is the right caveat to include and is included.
- `zarr`/`rasterio` `Window.toslices()` slicing of `(bands, rows, cols)` is correct.
- The mutable-default, `eval`, and `except Exception: pass` callouts in the readability "Bad" function are all genuinely present and correctly diagnosed.
- The pytest walkthrough (steps 3-6) is correct, including the deliberate-bug output and the point that the integration test keeps passing under that bug.
- The safety-net test rewrite uses `hl_lines="6 7 9 20-28"`; I checked the line numbers, they highlight exactly the changed lines.
- `properdocs build` completes with no broken internal links or anchors.

______________________________________________________________________

## 2. Structure and alignment with the plan

### S1. Page order fights the learning curve (confirms Argon 2.1, and I agree)

Current order: why → **designing_for_change** (ABCs, Liskov, dependency inversion, class diagrams) → **writing_readable_code** (naming, nesting, dict-vs-elif, dataclasses) → patterns. For readers with no SE background, page 2 is the steepest page in the section and page 3 is the most basic. Swapping them also fixes two continuity breaks:

- The readability page's registry progression flows directly into `patterns/factory.md`, which cites it.
- SOLID/composition flows directly into Strategy/Bridge, which reuse `DataSource` and the composition idea.

The current order was inherited from the talks' running order (P1 s10-14 before s15-19), which is no longer a constraint since the docs are now the primary artifact. The swap requires updating `../../../docs/SUMMARY.md`, `PLAN.md` (its "no plan drift" rule applies), and a few cross-link anchors, nothing more.

### S2. "Specifications as contracts" is promised and absent (confirms Argon 2.2.1)

`designing_for_change.md`'s front matter advertises "SOLID principles, dependency injection **and specifications**" and `PLAN.md` lists "specifications as contracts" as planned content. The body has no specifications section; the topic survives only as a bullet inside "With coding agents". This is the biggest content gap in the section: contracts (tensor shapes, dtypes, units, CRS, ranges, stated in docstrings and types) are the highest-leverage habit on this page for ML readers, and they are the prerequisite for the spec bullet in the agents section to land. Add a short section, the "Tests are not validation" table on the testing page can be cross-referenced as its runtime half.

### S3. Plan drift, lower stakes but worth closing

- `index.md` lost the "read before the talks" framing (PLAN L93). If the talks still happen, restore one sentence; if not, update PLAN and drop it.
- "Per-page Further reading with the deck links" (PLAN L44): no deck link appears anywhere. Probably an intentional call (Drive links are not shareable), but then PLAN should say so, as it does for other exclusions.
- The PLAN's format rule ("each page ends... with a 'With coding agents' section") is met on all seven main pages, but the four pattern pages have none. The PLAN's own table excludes them, so this is defensible; `factory.md` was the one with an obvious candidate (agents over-apply registries and factories, the parent page says as much). Optional.

### S4. `howto/index.md` is bare (confirms Argon 2.2.3)

No front matter, no intro sentence. The visible symptom on the parent index is real: it is the only `<!-- subpages -->` bullet without a description. One-line fix (`description: ...` plus a scope sentence).

### S5. New finding: the same page uses two different `Trainer` classes

`designing_for_change.md` defines `Trainer(data_source=...)` (L117-128), then the composition section (L234-241) calls `Trainer(model=..., preprocessing=..., logger=..., metric=...)` as if it were the same class. It is not: different constructor, different job. On a page whose entire argument is that names and interfaces carry meaning, an unremarked constructor change forces the reader to re-derive what `Trainer` is. Rename the second (e.g. `SegmentationTrainer`) or bridge with one sentence.

### S6. Page length, noted not condemned

`howto/refactoring.md` is 512 lines, roughly double the plan's "condensed, scannable" target. Most of the length is the Before/After tabs re-printing code the reader has already seen step by step, which is the point of the tabs. Acceptable. If it must shrink, the "Further steps" and "Other techniques" subsections are the natural trim.

______________________________________________________________________

## 3. Relevancy for ML researchers

The section's example domain is its biggest strength: Sentinel-2 tiles, GeoTIFF/Zarr, timm, NetCDF unit conversion, cluster job costs. No generic Java toys. Three gaps, all endorsed from the Argon review after checking them against the content:

- **R1. Preprocessing fit on train only** (Argon 3.1). The section repeatedly uses `normalize`/`preprocess` examples with statistics computed on whatever tensor arrives, and never once warns that normalization statistics must be fit on the split and applied to val/test. Train/test leakage is the canonical ML silent bug; one `!!! warning` on `testing_research_code.md` (next to the what-to-test table) and it also retroactively justifies the injection examples.
- **R2. Overfit-one-batch and gradient-flow checks** (Argon 3.2). `testing_research_code.md` L76-84 lists what to test at the right level of abstraction, but for this audience the two highest-yield named techniques ("drive the loss down on one synthetic batch; assert gradients are non-`None` and non-zero") are absent by name. `howto/refactoring.md` L489-503 already contains a working version of the first; the guide should name the practice it demonstrates.
- **R3. "Validation" vocabulary collision** (Argon 3.3). The Tests-vs-Validation table (L63-70) means runtime input validation; an ML reader reads "validation" as the val split, three lines above the page's own use of "evaluation" for model quality. Rename the column ("runtime checks") and the collision disappears.

One addition of my own:

- **R4. Shape assertions at boundaries** are named as a thing to test (`testing_research_code.md` L83) but never shown. A two-line `assert x.shape == (B, C, H, W)` example, on the same page, would make the abstract bullet concrete. Cheap and directly transferable.

What is *right* here, so it does not get "generalized" away in revision: the geospatial Bridge example (the best page in the section), the cluster-job-cost framing of integration tests, the config/registry progression, and treating evaluation as research rather than testing.

______________________________________________________________________

## 4. Consistency

### C1. Self-check boxes: two formats, three positions (confirms Argon 4.1)

`!!! Info "Questions to ask yourself"` appears mid-page (why L42, testing L92) or above "With coding agents" (designing L262, refactoring L90, code_review L76); two pages use `## Questions to ask yourself` *after* agents (readable L341, design_patterns L94). The PLAN specifies the admonition form before the agents section. Standardize on one. Note for whoever fixes this: `coding-agents/` itself uses the `!!! Info "Questions to ask yourself"` form mid-page, so matching that convention keeps the two sections coherent; the goal is one rule applied uniformly, whichever way it is decided.

### C2. Admonition casing and titles drift within the section (partially confirms Argon 4.2)

Same section: `!!! info`, `!!! Info`, `!!! warning`, `!!! Warning`, `!!! Tip` all coexist; two boxes are titled `"Warning!"` with nothing added; the `!!! Warning "Notice"` disclaimer appears verbatim on four pages (index, designing, readable, howto/refactoring) but not on `patterns/*` or `first_tests.md`, which need it just as much. Keep the notice once on `index.md` (the pages readers hit first), give the two `"Warning!"` boxes descriptive titles, and pick one casing. Small correction to Argon: the claim that "the rest of the repository uses lowercase" is not accurate; `coding-agents/` uses `!!! Info` in places too. Pick one convention repo-wide or at least section-wide, and say which in `../../../CONTRIBUTING.md`.

### C3. Typos and small wording errors (verified line by line; Argon 1.7 list confirmed, additions marked +)

| Location                           | Text                                                           | Fix                                                                                      |
| ---------------------------------- | -------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| `index.md` L31                     | "Continously"                                                  | Continuously                                                                             |
| `index.md` L36                     | "a more experienced developers/researchers"                    | developer or researcher                                                                  |
| `why_code_quality_matters.md` L99  | "turns into core foundation"                                   | turns into a core foundation                                                             |
| `why_code_quality_matters.md` L139 | "needs it ?" / "until it's scope"                              | "needs it?" / "until its scope"                                                          |
| `designing_for_change.md` L170     | "- Each modification"                                          | lowercase after dash                                                                     |
| `designing_for_change.md` L275     | "is single new class"                                          | is a single new class                                                                    |
| `writing_readable_code.md` L343    | "in a few minute"                                              | minutes                                                                                  |
| `writing_readable_code.md` L277    | section heading "3. Discoverability", body OK                  | (no issue, listed for context: A2 above sits inside it)                                  |
| `testing_research_code.md` L74     | "(or even production concern)"                                 | "or production systems"                                                                  |
| `testing_research_code.md` L94     | "how long will it take until you noticed?"                     | fix tense pairing                                                                        |
| `howto/first_tests.md` L50         | "two functions", the block defines three                       | three, or drop `read_data` from the count sentence                                       |
| + `howto/first_tests.md` L18       | "with a coding agent. You learn..."                            | fine as is, listed because the Tip's title casing (C2) applies                           |
| + `writing_readable_code.md` L107  | "Bad" tab raises `RuntimeError`, later tabs raise `ValueError` | intentional-looking; if intentional, the tab prose should say the error type changes too |
| + `patterns/strategy.md` L131      | `raw_image` used but never defined                             | use `image` from context or add a sample-array line                                      |

### C4. Terminology, mostly clean

"research code / production code / application" usage is consistent; "evaluation" is used correctly for model quality. The single collision is "validation" (R3 above).

______________________________________________________________________

## 5. Relationship to the Argon review

- **Agree and independently confirmed:** A1, A2, A3, A4, A5, A7 (performance half), the page-order swap (S1), missing specifications (S2), bare `howto/index.md` (S4), duplication of `DataSource` between page 2 and Strategy (their 2.3, I would fix it by letting Strategy keep the ABC/Protocol comparison and cut its diagram, referencing page 2 for the example, rather than their proposed new normalizer example, which adds a second running example to a section that already juggles two), R1-R3, C1-C3.
- **Disagree or correct:** Argon 4.2's claim that the rest of the repo uses lowercase admonitions is not accurate (see C2). Argon 1.4 overstates the `zarr.open_array` API problem; the call is valid-but-deprecated, the real issue is per-call opening.
- **Missed by Argon, added here:** the `GridSampler` coverage gap (A6), the likely-invalid `pretrained_cfg` string usage (A8), the two-`Trainer` inconsistency within one page (S5), `raw_image` (C3), the undecided plan drift on deck links and the talks note (S3).
- **Not carried forward from Argon:** their P2 suggestion to mention `StrEnum`/`Literal` is good but I would scope it to one sentence in the "Even better" tab rather than a new concept; the constants story is the lesson there and enums are the obvious next step, not the point.

______________________________________________________________________

## 6. Priority summary

| Priority | Files                      | Change                                                                                                                            |
| -------- | -------------------------- | --------------------------------------------------------------------------------------------------------------------------------- |
| **P0**   | `writing_readable_code.md` | Fix the `ValueError` two-argument bug (A1); release the trapped prose (A2)                                                        |
| **P0**   | `patterns/factory.md`      | Replace the never-reproduces "loss is always zero" claim with the double-softmax silent failure (A3)                              |
| **P1**   | `howto/refactoring.md`     | Add `model.train()`/`model.eval()`, add `random_state` (A4, A5)                                                                   |
| **P1**   | `designing_for_change.md`  | Add the "specifications as contracts" section its description promises (S2); reconcile the two `Trainer` constructors (S5)        |
| **P1**   | `SUMMARY.md`, `PLAN.md`    | Swap pages 2 and 3, update cross-links and plan order (S1)                                                                        |
| **P1**   | `patterns/bridge.md`       | Fix `GridSampler` coverage or its docstring (A6); open the Zarr store once (A7)                                                   |
| **P2**   | `writing_readable_code.md` | Verify and fix the `pretrained_cfg` aside (A8)                                                                                    |
| **P2**   | `howto/index.md`           | Add front matter and one scope sentence (S4)                                                                                      |
| **P2**   | `testing_research_code.md` | Rename "Validation" column (R3); name overfit-one-batch and gradient checks (R2); leakage warning (R1); shape-assert example (R4) |
| **P2**   | all pages                  | Self-check box format + position (C1); admonition casing and banners (C2); typo table (C3)                                        |
| **P3**   | `PLAN.md`                  | Record decisions on deck links and talks note, or restore them (S3)                                                               |

**Bottom line:** publishable after the P0/P1 fixes. The two P0 bugs are five-minute fixes that protect the section's credibility; the specifications gap and the page swap are the two changes that would move it from good to genuinely well-taught.
