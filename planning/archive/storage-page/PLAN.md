# Storage Page Plan

## Goal

One short, slightly tongue-in-cheek guide in `clusters/`: where to put each kind of data on
the Mila and DRAC clusters, and why.

## Page: `../../../docs/sections/clusters/where_to_store_your_data.md`

Organized by kind of data, not by cluster.

1. Intro (2-3 lines) + TL;DR table: what | Mila | DRAC | why.
    Rows: code, Python envs, caches, raw datasets, processed datasets, experiment outputs,
    pretrained weights, in-job hot I/O, long-term keepers.
2. Three rules of thumb (scratch forgets, small files hurt, `$HOME` is not a landfill).
3. One short section per filesystem: `$HOME`, `$SCRATCH`, `$SLURM_TMPDIR`, project space,
    archive/nearline, Mila read-only datasets/weights. Mila numbers from
    docs.mila.quebec; DRAC numbers omitted (vary per cluster), link Alliance wiki.
4. Moving caches out of `$HOME`: env vars for HF, uv, pip, torch, wandb.
5. Staging data in a job: `sbatch` snippet, data in `$SLURM_TMPDIR`, checkpoints straight to
    `$SCRATCH` so a timeout doesn't lose them.
6. Checking quotas: `disk-quota`, `df -h $ARCHIVE`, `diskusage_report`.
7. Moving data between clusters: tar + rsync, Globus for big transfers.

## Steps

1. Page + `SUMMARY.md` nav entry. Build. Review.
2. Replace storage bullets in `setting_up_drac_account.md:61-71` with a link; add link in
    `which_cluster_should_i_use.md:36`. Build. Review.

## Decisions

- DRAC quotas and scratch purge period not stated (Mila docs say 3 months, Alliance docs
    historically 60 days; Alliance wiki not fetchable to confirm). Link the policy.
- DRAC code and venvs in `$HOME`; compressed raw datasets and keepers in project space;
    `/nearline` for cold copies. Matches Alliance glossary and Mila's DRAC page (checked
    via search snippets; Alliance wiki blocks direct fetch).
- Added "But I'm Running Out of Space!" section after "Checking Your Quota".

## Validation

- `make build-docs` passes.
- `pre-commit run` on changed files passes (mdformat, link check).
- No em dashes; no "simply/just/easy/obviously".
