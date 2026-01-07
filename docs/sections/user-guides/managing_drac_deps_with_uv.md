# Managing Dependencies and Environments on DRAC with UV

[Link to uv package](https://github.com/astral-sh/uv)

This small write-up is to explore ways to manage environments inside running jobs on DRAC, when our projects
require either newer or missing versions of the dependencies than are available in the DRAC pre-built wheels.

Since Rorqual compute nodes are not connected to the internet, we can't simply install them inside a running job.
We need to build an environment on the login nodes and re-use it in our jobs (which can cause slowdowns/performance
issues in some cases, especially compared to building from pre-built wheels).

For reference, DRAC recommends using pre-built python wheels and to build virtual environments
inside each job you execute on the cluster.

(See : https://docs.alliancecan.ca/wiki/Python#Creating_virtual_environments_inside_of_your_jobs)

This serves as a base for further tests to evaluate runtime performance of different environment
management strategies.

______________________________________________________________________

I created my base environment using `virtualenv .venv` at the root of my repository/test-folder.

Using `uv` to created my base environment (or my envs inside the scripts below) always led to errors in my tests...

I installed all the dependencies in my local env using `uv sync` so I could also populate my cache on Rorqual
(which I'm pretty sure you already did)

To replicate with a test environment:

- Create a new folder and `cd` into it
- `virtualenv .venv`
- `uv init --package --build-backend hatch -p 3.12`
- `uv add torch numpy`
- `uv sync`

## Sync from cache approach

I used the following test script to try the `uv sync --offline` approach:

```bash
#!/bin/bash
#SBATCH --account=ctb-drolnick
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --mem-per-cpu=8G
#SBATCH --cpus-per-task=1
#SBATCH --time=0-01:15
#SBATCH --tmp=5G
#SBATCH --output=sync-env-%j.txt

module load python/3.11.5

echo ""
echo "### Step 1 : Create venv in SLURM_TMPDIR"

virtualenv $SLURM_TMPDIR/.venv

echo ""
echo "### Step 2 : Activating SLURM_TMPDIR"

source $SLURM_TMPDIR/.venv/bin/activate
which python3

echo ""
echo "### Step 3 : Proceeding to installation"

#
# Change line below to reflect your own setup
#
cd ~/git-repositories/test-uv && UV_PROJECT_ENVIRONMENT=$SLURM_TMPDIR/.venv uv sync --no-progress --link-mode=copy --offline

echo ""
echo "### Step 4 : Testing installation"

which python3
python3 --version
python3 -c "import torch; print(torch.cuda.is_available()); t = torch.rand(10, 10).cuda(); print(t.device)"

echo ""
echo "### Step 5 : Forceful script exit"

exit 0
```

`UV_PROJECT_ENVIRONMENT` is key here, as outlined in this PR : <https://github.com/astral-sh/uv/pull/6834>

In my case, I created a very simple `pyproject.toml` and `uv.lock` files with only `torch` and `numpy` as dependencies.

The script sometimes hangs at the installation step, haven't found exactly why though. Maybe heavy read/write operations
by other users on the same nodes/drives?

It does work with a fuller dependency list and corresponding `uv.lock` file, but it can easily take
around 45 minutes or more in my tests...

## Copy `.venv` to `SLURM_TMPDIR` approach

I also tried to just copy my existing `.venv` to `SLURM_TMPDIR` and it was quite quick, even with a full
dependency list (a few minutes usually).

2 particularities :

- I first zipped my local (Rorqual) environment, using `zip -r venv.zip .venv`
- the `sed` line is very important below in step 2, as it makes the necessary change to the copied activate
    script (since I copied my original venv)

```bash
#!/bin/bash
#SBATCH --account=ctb-drolnick
#SBATCH --ntasks=1
#SBATCH --gres=gpu:1
#SBATCH --mem-per-cpu=8G
#SBATCH --cpus-per-task=1
#SBATCH --time=0-00:30
#SBATCH --tmp=5G
#SBATCH --output=copy-env-%j.txt

module load python/3.11.5

echo ""
echo "### Step 1 : Create venv in SLURM_TMPDIR"

#
# Change line below to reflect your own setup
#
cp ~/git-repositories/test-uv/venv.zip $SLURM_TMPDIR/venv.zip

unzip -q $SLURM_TMPDIR/venv.zip -d $SLURM_TMPDIR/
rm $SLURM_TMPDIR/venv.zip

echo ""
echo "### Step 2 : Activating SLURM_TMPDIR"

ls -la $SLURM_TMPDIR/
new_value="$SLURM_TMPDIR/.venv"
sed -i '/^VIRTUAL_ENV=/c\VIRTUAL_ENV=$new_value' $SLURM_TMPDIR/.venv/bin/activate
source $SLURM_TMPDIR/.venv/bin/activate

echo ""
echo "### Step 3 : Skipping - No install phase"

echo ""
echo "### Step 4 : Testing installation"

which python3
python3 --version
python3 -c "import torch; print(torch.cuda.is_available()); t = torch.rand(10, 10).cuda(); print(t.device)"

echo ""
echo "### Step 5 : Forceful script exit"

exit 0
```

One major caveat, however. As you can see, my tests are somewhat superficial, so I don't know if these approaches have deeper errors waiting to be discovered.
