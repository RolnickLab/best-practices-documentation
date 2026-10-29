---
description: which filesystem to use for code, environments, datasets and results.
---

# Where to Store Your Data on the Clusters

Every cluster filesystem has a personality. Some are small and careful, some are huge
and forgetful, and one vanishes the moment your job ends. Put the wrong thing in the wrong
place and you get slow jobs, a full quota, or a purge that eats three months of results.

This page tells you what goes where on the Mila and Digital Research Alliance of Canada
(DRAC) clusters, and why.

## TL;DR

| What                                                                | Mila                                                                | DRAC                                                                               | Why                                    |
| ------------------------------------------------------------------- | ------------------------------------------------------------------- | ---------------------------------------------------------------------------------- | -------------------------------------- |
| Code, configs, dotfiles                                             | `$HOME`                                                             | `$HOME`                                                                            | Small, backed up                       |
| Python environments                                                 | `.venv` in your repo                                                | `.venv` in your repo, rebuilt in `$SLURM_TMPDIR` for jobs                          | Close to the code they serve           |
| Caches (pip, uv, Hugging Face, ...)                                 | `$SCRATCH`                                                          | `$SCRATCH`                                                                         | Big, many files, regenerable           |
| Raw datasets                                                        | `/network/datasets` if it's there, else `/network/projects/<group>` | `~/projects/<allocation>/<username>/`, compressed. Cold safety copy in `/nearline` | Hard to get again, backed up           |
| Processed datasets                                                  | `$SCRATCH`                                                          | `$SCRATCH`                                                                         | Big, fast, regenerable                 |
| Experiment outputs (checkpoints, logs, Weights & Biases (W&B) runs) | `$SCRATCH`                                                          | `$SCRATCH`                                                                         | Big, fast, mostly disposable           |
| Results you want to keep                                            | `/network/projects/<group>`                                         | `~/projects/<allocation>/<username>/`, compressed                                  | Backed up, shared with the group       |
| Pretrained weights                                                  | `/network/weights` if it's there, else `$SCRATCH`                   | `$SCRATCH`                                                                         | Big, regenerable                       |
| Data a running job reads a lot                                      | `$SLURM_TMPDIR`                                                     | `$SLURM_TMPDIR`                                                                    | Local disk, fastest by far             |
| Long-term cold storage                                              | `$ARCHIVE`                                                          | `/nearline`                                                                        | Cheap space for things you rarely read |

## Three Rules of Thumb

1. **Scratch forgets.** If a file only lives on `$SCRATCH` and you can't regenerate it,
    assume it's already gone and you haven't been told yet.
2. **Small files hurt.** Network filesystems handle one 50 GB file well and 500,000 small
    JPEGs badly. Pack datasets into archives (`.tar`, `.zip`, HDF5, WebDataset shards).
3. **`$HOME` is not a landfill.** Neither is DRAC project space. Both are small and
    backed up: keep them for things that are small and precious.

## The Filesystems

### `$HOME`: Small, Safe, Slow

- **Mila:** 100 GB and 1 million files, backed up daily.
- **DRAC:** usually smaller quota than Mila, backed up. (See [DRAC's Filesystem Quotas and Policies page](https://docs.alliancecan.ca/wiki/Storage_and_file_management#Filesystem_quotas_and_policies))

Put your code, configs, dotfiles and Python environments here. On DRAC, with less room,
[moving caches out](#moving-caches-out-of-home) is not optional.

Don't point job outputs here: it's the slowest filesystem, and a full `$HOME` breaks every
tool that writes a config or cache file.

Watch the file count as much as the size: one Conda environment can hold tens of
thousands of files.

### `$SCRATCH`: Big, Fast, Forgetful

- **Mila:** 5 TB, no file limit. Files unused for 90 days are deleted, sooner if the
    filesystem is more than 90% full. Not backed up.
- **DRAC:** large quota, purged regularly, not backed up. See the
    [Alliance scratch purging policy](https://docs.alliancecan.ca/wiki/Scratch_purging_policy).

This is your workbench: processed datasets, checkpoints, logs, caches, W&B runs. Anything
worth keeping gets copied to project space before the purge finds it.

Don't `touch` files to dodge the purge. Admins notice, and DRAC's policy forbids it.

### `$SLURM_TMPDIR`: Fastest, Gone at Job End

A local disk on the compute node, created for each job and wiped when it ends.

Copy your dataset here at the start of a job and read it from here. It's the only
place where many small files don't hurt. See [Staging Data in a Job](#staging-data-in-a-job).

### Project Space

Same job on both clusters: shared, backed up, for things worth keeping. DRAC's is tighter.

**Mila, the shared fridge:** `/network/projects/<group>/`, 1 TB and 1 million files per
group, backed up daily. Ask the helpdesk to create one.

Raw datasets that are hard to get again, final results, and anything the group shares.
Keep the file count low (compressed archives), and label your things: whatever you leave
here, everyone else has to live with.

**DRAC, the shared pantry:** `~/projects/<allocation>/` (for example `def-drolnick`),
backed up, with a size and file limit shared by everyone on the allocation. Your files go
in your own folder, `~/projects/<allocation>/<username>/`.

Compressed raw datasets and results worth keeping, as a few large archives. No code, no
environments, no loose checkpoints: your 200 GB of checkpoints here is everyone's problem.

### Archive and Nearline: the Attic

- **Mila:** `$ARCHIVE`, 5 TB per user. Reachable only from login and CPU-only nodes. Not
    backed up.
- **DRAC:** `/nearline`, tape-backed. Slow to read back, and meant for a few large files.

For the raw copy of a dataset you hope to never need again, or a finished project. Pack
things into a few large archives before moving them here.

### Read-Only Datasets and Weights (Mila)

`/network/datasets` and `/network/weights` hold curated datasets and model weights. Check
them before downloading ImageNet for the 47th time.

## Moving Caches Out of `$HOME`

Package managers and ML libraries cache downloads in `~/.cache` by default, which fills
`$HOME` fast. Add this to your `~/.bashrc` to send them to `$SCRATCH`:

```bash
export PIP_CACHE_DIR="$SCRATCH/.cache/pip"
export UV_CACHE_DIR="$SCRATCH/.cache/uv"
export HF_HOME="$SCRATCH/.cache/huggingface"
export TORCH_HOME="$SCRATCH/.cache/torch"
export WANDB_DIR="$SCRATCH/wandb"
export WANDB_CACHE_DIR="$SCRATCH/.cache/wandb"
export WANDB_DATA_DIR="$SCRATCH/.cache/wandb-data"
```

Caches on `$SCRATCH` get purged too. That's fine: they redownload.

Two side effects with `uv`:

- `uv` can't hardlink across filesystems, so it copies instead and prints a warning. Set
    `export UV_LINK_MODE=copy` to silence it.
- On DRAC, [offline installs in jobs](howto/env_drac_jobs.md) rely on the cache. If a purge
    removed it, run `uv sync` again on a login node.

For `poetry`, see [Cache management](../python/pkg_poetry.md#cache-management).

## Staging Data in a Job

Extract one archive from `$SCRATCH` into `$SLURM_TMPDIR`, and read from local disk. Write
checkpoints straight to `$SCRATCH`, so that a job hitting its time limit doesn't take
them with it.

```bash
#!/bin/bash
#SBATCH --gres=gpu:1
#SBATCH --time=12:00:00
set -euo pipefail

# One big file over the network, then many small files on local disk
tar -xf "$SCRATCH/datasets/my_dataset.tar" -C "$SLURM_TMPDIR"
mkdir -p "$SCRATCH/experiments/$SLURM_JOB_ID"

python train.py \
    --data-dir "$SLURM_TMPDIR/my_dataset" \
    --output-dir "$SCRATCH/experiments/$SLURM_JOB_ID"
```

## Checking Your Quota

```console
$ disk-quota            # Mila: $HOME and $SCRATCH
$ df -h $ARCHIVE        # Mila: $ARCHIVE
$ diskusage_report      # DRAC: all filesystems, including project space
```

## But I'm Running Out of Space!

Deep breath. Quotas count two things: bytes and files. The commands above tell you which
one you hit.

### 1. Find the Culprit

Run the following commands from the folder that's full (ex. `$HOME`, `$SCRATCH`, etc.):

```console
$ du -sh -- * .[!.]* 2>/dev/null | sort -h | tail             # biggest folders
$ du --inodes -s -- * .[!.]* 2>/dev/null | sort -n | tail     # folders with the most files
```

### 2. Round Up the Usual Suspects

- **Caches:** `pip cache purge`, `uv cache clean`, `conda clean --all`,
    `huggingface-cli delete-cache`. Then [move them out of `$HOME`](#moving-caches-out-of-home)
    so it doesn't happen again.
- **Old environments:** the `.venv` of a project you left last year, and that one Conda
    environment per paper. Your lock file can rebuild them.
- **Checkpoints:** keep the last one and the best one. A checkpoint for every epoch of a
    run you'll never resume isn't a backup, it's hoarding.
- **Logs:** thousands of `slurm-*.out` files and synced offline W&B runs
    (`wandb sync --clean`). Small, but they eat the file quota.

`rm` on a cluster has no trash can. Read the path twice.

### 3. Move It Instead of Deleting It

- **Many small files:** pack them into one archive (`tar -cf results.tar results/`).
- **Regenerable:** move it to `$SCRATCH`.
- **Cold but precious:** move it to `$ARCHIVE` (Mila) or `/nearline` (DRAC).

### 4. Still Stuck?

- **Mila:** ask the helpdesk for a bigger project quota.
- **DRAC:** the project quota belongs to the whole allocation. Talk to the lab and your
    Principal Investigator (PI)
    before asking for more: increases go through the allocation.

## Moving Data Between Mila and DRAC

Pack the data first, then send it to DRAC `$SCRATCH` with `rsync`, from a Mila login
node:

```console
$ rsync -av --partial --progress my_dataset.tar <drac-cluster>:scratch/
```

`<drac-cluster>` is an SSH host alias, such as the ones
[milatools](https://github.com/mila-iqia/milatools#mila-init) sets up. For large
transfers, use [Globus](https://docs.alliancecan.ca/wiki/Globus). See
[Transferring data on DRAC](https://docs.alliancecan.ca/wiki/Transferring_data) for
other options.

## Official Documentation

- [Mila cluster storage](https://docs.mila.quebec/technical_reference/clusters/mila/storage/)
- [Mila guide to DRAC storage](https://docs.mila.quebec/technical_reference/clusters/drac/#storage)
- [Alliance storage and file management](https://docs.alliancecan.ca/wiki/Storage_and_file_management)
