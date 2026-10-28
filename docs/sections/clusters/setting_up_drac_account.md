# Setting Up Your DRAC Account

## Creating your Account

Follow the [Digital Research Alliance of Canada (DRAC) instructions](https://docs.mila.quebec/technical_reference/clusters/drac/), adapted to your position.

!!! Info "Reminder"

    For Yoshua's allocation, there is an additional step [documented here](https://docs.mila.quebec/technical_reference/clusters/drac/?h=drac#access-to-mila-global-allocation) in the Mila Technical Documention.

**Be sure to create your account with your MILA email address.**

### Complementary instructions

_Below are additional instructions and clarifications based on common questions received from new lab members._

After account creation, you need to apply to a new role in your profile on the Alliance's site (see image below).

![New Role](../../img/apply_for_role.png)

![Add Role](../../img/add_role.png)

Institution and Department in the **Add Role** form are **YOUR** Institution and Department, not your sponsor’s.

The **Position** is your position relative to your Sponsor.

If you get an error message, try some other combination as long as it makes some kind of sense.

If you are currently a student, use your current school as your institution. If you are an intern or employee who has finished their degree, use _McGill University_ (as you are hired by the lab). If you were hired directly by Mila, use _Mila_.

In all cases, use _External Collaborator_ if your institution doesn't match the institution of the sponsor you are applying to.

For example:

- Mila student (registered at McGill)
    - Institution : McGill University
    - Department : Computer Science - Mila
    - Position:
        - If applying to David’s allocation : [ Undergraduate | Master’s | Doctoral | Postdoctoral ] Student
        - If applying to Yoshua’s allocation : External Collaborator
    - Sponsor:
        - The relevant CCRI. See the **Sponsors** section

!!! info "Sponsors"

    [See the private Wiki.](https://github.com/RolnickLab/best-practices-documentation/wiki/DRAC-%E2%80%90-Compute-Canada)

## Intro to DRAC

_Historical note, DRAC used to be called **Compute Canada**. Depending on the source, either DRAC or Compute Canada is used._

One of the main differences between the Mila cluster and the DRAC clusters is that DRAC clusters do not allow Conda. Dependencies should therefore be managed with pip [(or better yet, using `uv`)](../python/pkg_uv.md) and through the module command.

To know more about the differences between DRAC clusters and the Mila cluster, see the [Which Compute Cluster Should You Use](which_cluster_should_i_use.md) page.

Most compute nodes on the DRAC cluster are also not connected to the internet (except Fir). This means that on a login node you can download things (like python dependencies), but on compute nodes you can’t.

In the case of dependencies you will have to use either Modules or pre-built python wheels. You’ll see examples of this in the documentation below, like creating a virtual environment for python using the **- - no-downloads** option for **virtualenv**.

- [General DRAC Guidelines for ML](https://docs.alliancecan.ca/wiki/AI_and_Machine_Learning/en)
- Python and virtual environments on DRAC : [Creating and using a virtual environment](https://docs.alliancecan.ca/wiki/Python#Creating_and_using_a_virtual_environment)
    - You'll also find examples of how to use those environments in `sbatch` scripts
- DRAC Modules, for dependencies outside of pip :[Using modules](https://docs.alliancecan.ca/wiki/Utiliser_des_modules/en)
- Choice of systems
    - You should probably choose between **Rorqual** or **Fir**
        - [Rorqual](https://docs.alliancecan.ca/wiki/Fir)
        - [Fir](https://docs.alliancecan.ca/wiki/Fir)
    - General SSH instructions for DRAC : [SSH on DRAC](https://docs.alliancecan.ca/wiki/SSH)
        - [Milatools can also be used to help with DRAC cluster access and ssh configuration](https://github.com/mila-iqia/milatools#mila-init)
    - [Mila guide to the different systems](https://docs.mila.quebec/technical_reference/clusters/drac/#digital-research-alliance-of-canada-clusters)
        - [Available systems and links to their documentation](https://docs.mila.quebec/technical_reference/clusters/drac/)
        - [Scripts example](https://docs.mila.quebec/technical_reference/clusters/drac/#script-example)
- Whatever the system chosen:
    - Which storage to use : [https://docs.mila.quebec/technical_reference/clusters/drac/#storage](https://docs.mila.quebec/technical_reference/clusters/drac/#storage)
        - You'll find a folder bearing your username in:
            - `projects/def-bengio`
            - `projects/def-drolnick`
            - `projects/rrg-bengio`
    - To see how much storage you have available in each project : `diskusage_report`
        - Keep in mind that this is shared between all users of each project
        - If your data is already downloaded and safe on the Mila Cluster, you can use rsync to send it to the appropriate system on DRAC : [Tranferring data on DRAC](https://docs.alliancecan.ca/wiki/Transferring_data)
            - Preferably to scratch
            - If you want to keep your downloaded data in its raw form on DRAC, I'd recommend zipping it and storing it somewhere on `/nearline` for safe keeping (if you're only planning to use it if there's a problem); if there's ever a need to use it again, you can unzip it to scratch and process it there instead of transferring it over a second time.
- Access to GPU
    - DRAC doesn't make choices for you, you have to specify which allocation should be used for each job you submit
        - ex. Adding `#SBATCH --account=rrg-bengioy-ad` to your script
        - See [How to run Jobs on the DRAC cluster](https://docs.alliancecan.ca/wiki/Running_jobs)
    - On Rorqual
        - You get to choose between `ctb-drolnick` (our lab's GPU time allocation) and `rrg-bengioy-ad` (Mila GPUs for DRAC)
        - On David's allocation, we have a total of 55 RGUs (Around equivalent of a full H100 node, for 4 years). Use it, but do so sparingly!
            - Spread your jobs on both `rrg-bengioy-ad` and `ctb-drolnick`, using `rrg-bengio-ad` for heavy lifting.
            - Think of `ctb-drolnick` like a express lane when time is short, to validate a job before launching a full sweep, or when you need an interactive session with GPU rapidly to debug things.
    - On Fir
        - `def-drolnick` for opportunistic GPU (meaning we don't have priority) and `rrg-bengioy-ad` (Mila GPUs for DRAC)
    - To see which allocations are available to you, log in to your DRAC account here and consult the **My Resources and Allocations** section : [https://ccdb.alliancecan.ca/](https://ccdb.alliancecan.ca/)

Again, everything is shared with the whole community on DRAC, be mindful of the resources you use and don't hesitate to ask questions on #compute-canada for appropriate use and optimization.
