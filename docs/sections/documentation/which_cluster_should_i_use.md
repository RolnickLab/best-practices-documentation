# Which Compute Cluster Should You Use

We have access to two types of compute clusters.

Below you'll find information about the Mila cluster, and the DRAC clusters.

To get an idea of what IS a compute cluster, please consult the following: [What is a compute cluster](https://docs.mila.quebec/Theory_cluster.html)

**Consult the [Cheat Sheet](https://docs.mila.quebec/Cheatsheet.html) when using the different clusters.**

## Mila Cluster

The Mila cluster is hosted in the province of Quebec. It is mainly aimed for regular development and running relatively small number of jobs per user at the same time (< 5). Scheduling is user-based. Priority is also influence by [the partitions used](https://docs.mila.quebec/Userguide_running_code.html#partitioning).

- [Official description of the Mila cluster](https://docs.mila.quebec/Information_roles_and_resources.html)
- [How to use the Mila cluster](https://docs.mila.quebec/Userguide_quick_start.html)

<img width="671" height="372" alt="mila_cluster" src="../../img/mila_cluster_pros_and_cons.png" />

## DRAC Clusters

The DRAC clusters are spread throughout Canada, and managed by different entities. While each cluster is built for different uses cases, most of them aim for general purpose scientific computing. Maximum amount of submitted jobs per user is usually around 1000.

Scheduling is based on the PI account (ex. Yoshua's or David's) instead of individual user. Partitions on DRAC are time based; see [DRAC's scheduling policies](https://docs.alliancecan.ca/wiki/Job_scheduling_policies)

- [Getting started on the DRAC clusters](https://docs.alliancecan.ca/wiki/Getting_started)
- [Getting access to DRAC](https://github.com/RolnickLab/best-practices-documentation/wiki/DRAC-%E2%80%90-Compute-Canada)
- [Running jobs on DRAC](https://docs.alliancecan.ca/wiki/Running_jobs)
- The different clusters:
    - [Rorqual](https://docs.alliancecan.ca/wiki/Rorqual/en)
    - [Tamia](https://docs.alliancecan.ca/wiki/TamIA/en)
    - [Narval](https://docs.alliancecan.ca/wiki/Narval/en)
    - [Fir](https://docs.alliancecan.ca/wiki/Fir)
    - [Nibi](https://docs.alliancecan.ca/wiki/Nibi)
    - [Cloud resources (Arbutus and others)](https://docs.alliancecan.ca/wiki/Cloud)
- [About storage and file management](https://docs.alliancecan.ca/wiki/Storage_and_file_management)
- [Using Python on DRAC](https://docs.alliancecan.ca/wiki/Python)

<img width="521" height="1391" alt="drac_cluster_vertical" src="../../img/drac_clusters_pros_and_cons.png" />
