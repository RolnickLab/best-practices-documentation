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

![image](https://github.com/user-attachments/assets/a9086634-d20a-419a-a5a0-ca9c2d1443af)

<br/>

**And then create a new project.**

![image](https://github.com/user-attachments/assets/e2c358bd-94bd-4208-a73d-ba16999e9194)

<br/>

**Choose a simple but unique name and there's no need to select or create an organisation:**

![image](https://github.com/user-attachments/assets/7e688b4a-6fa8-4868-8a2c-32488b413289)

<br/>

**And also select the project:**

![image](https://github.com/user-attachments/assets/962573a8-b42a-4fb8-bc28-61d3a11ad24a)

<br/>

**Then, make sure to enable the Cloud Resource Manager API:**

![image](https://github.com/user-attachments/assets/74654f02-7f0b-4707-9c8b-13e9a61da430)

<br/>

---

![image](https://github.com/user-attachments/assets/0c17da80-d2c2-4bd8-bb81-377af52453c8)

<br/>

---

![image](https://github.com/user-attachments/assets/57cbd5a7-fb4e-4055-bf48-b9fd95a6cee4)


## Configuring the tools

### Install Google Cloud CLI tools

Download utilities, from where you will want to interact with Google Cloud Storage. 
[https://cloud.google.com/sdk/docs/install#linux](https://cloud.google.com/sdk/docs/install#linux)

If on the cluster, make sure to use the *Linux* approach, and download the utils via curl and choose the Linux 64-bit(x86_64) package:

![image](https://github.com/user-attachments/assets/5c42853d-edd1-4662-be2a-586aa6350d52)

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

You will still need to configure authentification if going through python, and the easiest way is through the Google CLI tools above.


## How to interact with Google storage buckets 

For the following, we'll be using a [Google's public landsat data](https://cloud.google.com/storage/docs/public-datasets/landsat)

So, the bucket's name is `gcp-public-data-landsat`

Using the browser console, it can be viewed here : https://console.cloud.google.com/storage/browser/gcp-public-data-landsat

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

* [Listing content](https://cloud.google.com/storage/docs/listing-objects#command-line)
* [Downloading](https://cloud.google.com/storage/docs/downloading-objects#storage-download-object-python)

### Accessing Requester Pays buckets

You first need to setup billing in your account : [https://cloud.google.com/billing/docs/how-to/manage-billing-account](https://cloud.google.com/billing/docs/how-to/manage-billing-account).

After this, all you need to do is to specify the billing project.

For example, if my project is name `base-project`, then I would do the above commands with the `-u` flag:

```shell
gsutil -u base-project ls gs://gcp-public-data-landsat/LC08/01/038/001/LC08_L1TP_038001_20210919_20210925_01_T1/
```

For more information about the *Requester Pays* function, see the following : 
[https://cloud.google.com/storage/docs/requester-pays](https://cloud.google.com/storage/docs/requester-pays)
