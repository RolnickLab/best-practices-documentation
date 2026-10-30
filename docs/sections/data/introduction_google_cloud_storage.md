---
description: use this when a dataset you need is hosted in a Google Cloud bucket, including "Requester Pays" buckets.
---

# Downloading Data from Google Cloud Storage

This documentation is a quick intro to how download data from Google Cloud Storage.

## Creating an account

To use Google Cloud in any capacity, you first need an account.

This being the Google Cloud Platform (GCP), you of course need a Google account.

Unless you are in a corporate environment, or required by the specific project,
you should probably use a personal account (not Mila or school account) as
you will probably want to retain your account after.

To create an account, follow the directions here : https://console.cloud.google.com/

If there is a *Start Free* option, you should definitely enable it, as it will help you explore
the possibilities. Most products/services have an [Always Free Tier](https://cloud.google.com/free?hl=en).

One the account created, you want to create a base project for your account.

<br/>

**Click on the Select a project in the top right of the screen:**

![image](../../img/gc_select_project.png)

<br/>

**And then create a new project.**

![image](../../img/gc_create_new_project.png)

<br/>

**Choose a short but unique name and there's no need to select or create an organization:**

![image](../../img/gc_create_new_project_2.png)

<br/>

**And also select the project:**

![image](../../img/gc_select_project_again.png)

<br/>

**Then, make sure to enable the Cloud Resource Manager API:**

![image](../../img/gc_enable_api.png)

<br/>

______________________________________________________________________

![image](../../img/gc_enable_api_2.png)

<br/>

______________________________________________________________________

![image](../../img/gc_enable_api_3.png)

## Configuring the tools

### Install Google Cloud CLI tools

Download utilities, from where you will want to interact with Google Cloud Storage.
[https://cloud.google.com/sdk/docs/install#linux](https://cloud.google.com/sdk/docs/install#linux)

If on the cluster, make sure to use the *Linux* approach, and download the utils via curl and choose the Linux 64-bit(x86_64) package:

![image](../../img/gc_install_cli.png)

Then you can follow the directions while going through these commands:

```shell
curl -O https://dl.google.com/dl/cloudsdk/channels/rapid/downloads/google-cloud-cli-linux-x86_64.tar.gz
```

```shell
tar -xf google-cloud-cli-linux-x86_64.tar.gz
```

```shell
./google-cloud-sdk/install.sh
```

**This last command will connect you to your GCP account and create the credentials i your Cluster user's account.**

```shell
./google-cloud-sdk/bin/gcloud init
```

### Installing python tools

First, create or activate a virtual environment. Then, install the appropriate library:

```shell
pip install google-cloud-storage
```

You will still need to configure authentification if going through python, and the most direct way is through the Google CLI tools above.

## How to interact with Google storage buckets

For the following, we'll be using a [Google's public landsat data](https://cloud.google.com/storage/docs/public-datasets/landsat)

So, the bucket's name is `gcp-public-data-landsat`

Using the browser console, it can be viewed here : <https://console.cloud.google.com/storage/browser/gcp-public-data-landsat>

### gsutils and gcloud

You can view and navigate the contents of the bucket like this:

```shell
gsutil ls gs://gcp-public-data-landsat/
```

We can also view a specific landsat scene:

```shell
gsutil ls gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/
```

#### Downloading

We can download with the following commands:

With `gsutil`

```shell
gsutil cp gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/LC08_L1TP_038001_20210919_20210925_01_T1_B1.TIF .
```

or with `gcloud`

```shell
gcloud storage cp gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/LC08_L1TP_038001_20210919_20210925_01_T1_B1.TIF .
```

We can also download a whole directory:

```shell
gsutil cp -r gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/ .
```

See the official documentation for other ways to access storage:

- [Listing content](https://cloud.google.com/storage/docs/listing-objects#command-line)
- [Downloading](https://cloud.google.com/storage/docs/downloading-objects#storage-download-object-python)

### Accessing Requester Pays buckets

You first need to set up billing in your account : [https://cloud.google.com/billing/docs/how-to/manage-billing-account](https://cloud.google.com/billing/docs/how-to/manage-billing-account).

After this, all you need to do is to specify the billing project.

For example, if my project is name `base-project`, then I would do the above commands with the `-u` flag:

```shell
gsutil -u base-project ls gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/
```

For more information about the *Requester Pays* function, see the following :
[https://cloud.google.com/storage/docs/requester-pays](https://cloud.google.com/storage/docs/requester-pays)
