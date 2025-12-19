# Hosting Datasets for Publications

*If you spot mistakes, wrong or out of date information, or if you’d like to contribute other hosting providers, please contact [Francis Pelletier](mailto:francis.pelletier@mila.quebec), comment and edit the documentation directly.*

## Is this documentation for me?

- Will you be publishing your work at some point?
- Will you need to distribute your datasets to people or organizations outside of Mila?
- Does that dataset need to be publicly accessible?

If you answered ***“yes”***, ***“maybe”*** or ***“I don’t know”*** to any of these questions, please keep reading!

Ok, so what does ***publishing a dataset*** even mean?

When submitting to a conference like Neurips, especially on the dataset track, you need to make your dataset available to the reviewers.

For example, here is a relevant link for the guidelines of Neurips 2025:

- <https://neurips.cc/Conferences/2025/CallForDatasetsBenchmarks>

As soon as you know you want to publish your dataset, find out the guidelines associated with the conference/journal you are aiming for.

Publishing a dataset usually requires 3 elements:

- The dataset
- Metadata for the dataset
- A License for the dataset

**DO NOT WAIT UNTIL THE LAST MINUTE!!!**

- You will have a lot of other things to do as the deadline approaches.

- As soon as your dataset has a *shape*, start to think about how you will publish it.

- Especially for large datasets, hosting it IS NOT TRIVIAL!

- Getting familiar with your chosen hosting provider beforehand will make for a much less stressful experience.

## Things to consider when choosing where to host your dataset

- How big is the dataset?
- How many files do I have?
- How big are the individual files in the dataset?
- What are my metadata requirements?
    - Ex.
        - [Croissant](https://docs.mlcommons.org/croissant/docs/croissant-spec.html) for Neurips submissions
        - [STAC](https://stacspec.org/en/about/stac-spec/) for geospatial data
        - [Kaggle](https://github.com/Kaggle/kaggle-api/wiki/Dataset-Metadata) metadata specification (which uses the [Data Package spec](https://specs.frictionlessdata.io//data-package/))
    - There is no unified metadata format yet and the requirements can vary by publication/conference and also by data source.
- Do I have licensing obligations?
    - Where does my data come from?
    - What is its current license?
    - Is commercial use allowed or not?
    - <https://choosealicense.com/>

## Where can I host my dataset?

In the following section, you will find information about:

- General description, and documentation links for the provider
- Dataset size restrictions
- Licensing restrictions
- Privacy and anonymity concerns for said provider

### HuggingFace

HuggingFace can be a great choice and currently the one we recommend the most; it is easy to work with, has a good API and tooling, and is already using the [Croissant metadata specification](https://docs.mlcommons.org/croissant/docs/croissant-spec.html), which is now a required standard for Neurips.

It also provides versioning for your dataset, which can also be useful while developing your model(s).

It can also be great for [model development, versioning](https://huggingface.co/docs/hub/en/models-uploading) and [even deployment](https://huggingface.co/docs/hub/en/spaces-overview) (though quite limited on the free tier).

- [Quick start](https://huggingface.co/docs/huggingface_hub/en/quick-start)
- [How to manage your HuggingFace repository](https://huggingface.co/docs/huggingface_hub/en/guides/repository)
- [Command Line Interface tool (CLI)](https://huggingface.co/docs/huggingface_hub/en/guides/cli)
- [API documentation to upload data](https://huggingface.co/docs/huggingface_hub/en/guides/upload) (if need be or CLI doesn’t work for your use case)

To know more about how to create datasets and fully profit from HuggingFace's features, [see this page](https://github.com/RolnickLab/best-practices-documentation/wiki/HuggingFace).

#### Size of dataset

Officially, no limit on total size or number of files, but going too far will probably trigger an email and/or warning. If your dataset is bigger than 300 GBs, however, you need to contact them to ask for more storage,
[please contact HuggingFace early!](https://huggingface.co/docs/hub/storage-limits#sharing-large-datasets-on-the-hub).

Known datasets go in the hundreds of GBs, but max file size should be below 50GB (reports of problems even above 40GB) It is recommended to split larger files into chunks of 20GB or less ([Repository limitations and recommendations](https://huggingface.co/docs/hub/en/repositories-recommendations))

The pro subscription, at the cost of $9 USD per month, to go over the 300GB limit.

#### Licensing

No restrictions on license choice.

#### Privacy and anonymity

Datasets can be private and anonymous. Datasets can be transferred from user to user quite easily.

However, privacy goes through user permissions. Therefore, to conform to the accessibility requirements for publications like Neurips, your Dataset needs to be public (at least for the review period).

Public datasets appear on the [Datasets page](https://huggingface.co/datasets) and are therefore discoverable without a direct link, which can be an issue if you require that your dataset be fully accessible (no user permissions) without being discoverable.

### Mila’s Google Drive

The procedure can be found here : <https://docs.mila.quebec/Userguide_datasets.html#publicly-share-a-mila-dataset>

Do note that the **Academic Torrent** is not available for the time being.

Mila’s Google Drive can be very simple and relatively quick as the upload is done directly from the Cluster’s storage drives by the ID team (Innovation and Development team). It does come with limitations however.

#### Size of dataset

Requests to host datasets on Mila’s Google Drive may get declined due to dataset size. Current hosted datasets are in the few dozens GBs and, baring exceptions, are smaller than 100 GB.

Be sure to check with the ID team (Innovation and Development team) if your dataset can be accepted before considering your choice set.

#### Licensing

No restrictions on license choice, but must be added manually (either as a file or your dataset’s metadata).

#### Privacy and anonymity

Datasets are shared through a user account belonging to an ID team member. This kind of sharing is therefore not anonymous and there is currently no procedure to make it so.

Mila’s Google Drive is therefore not recommended for publications like Neurips for the double blind review phase.

### Zenodo

Great and simple way to share datasets. No license restrictions on what you can assign to your dataset (even custom licenses). Allows for DOI creation/assignment.

Zenodo also allows for dataset versioning.

- [What is Zenodo](https://about.zenodo.org/)
- [Guide on how to publish datasets for double-blind review with Zenodo](https://github.com/dgraziotin/disclose-data-dbr-first-then-opendata#double-blind-data-submission-on-zenodo)
- [Zenodo documentation on how to upload data](https://help.zenodo.org/docs/deposit/create-new-upload/)
- [Zenodo API](https://developers.zenodo.org/)
    - IMPORTANT! Using Python’s ***requests*** library is reported to be problematic for large datasets; using ***curl*** usually gives better results
        - <https://developers.zenodo.org/?shell#introduction>
        - <https://github.com/jhpoelen/zenodo-upload>

#### Size of dataset

- 50 GB per dataset, and 100 files
- However, it is possible to create many datasets per account
    - Therefore, you could create a first Zenodo dataset item with your full dataset description and links to other Zenodo dataset items

#### Licensing

No restrictions on license choice.

#### Privacy and anonymity

Anonymity is possible as the user name is not visible, and author name is editable.

However, privacy goes through user permissions. Therefore, to conform to the accessibility requirements for publications like Neurips, your Dataset needs to be public (at least for the review period).

Draft datasets on Zenodo cannot be shared with unauthenticated users; they must be published. Public published datasets can appear on the [Main page](https://zenodo.org/), are searchable and are therefore discoverable without a direct link, which can be an issue if you require that your dataset be fully accessible (no user permissions) without it being discoverable.

### Figshare

Great and simple way to share datasets. Allows for DOI creation/assignment and private links.

- [What is Figshare](https://info.figshare.com/about/)
- [Guide on how to publish a dataset for double-blind review using Figshare](https://github.com/dgraziotin/disclose-data-dbr-first-then-opendata?tab=readme-ov-file#double-blind-data-submission-on-figshare)
- [Figshare documentation on how to upload data](https://info.figshare.com/user-guide-category/uploading-and-managing-files/)
- [Figshare API](https://docs.figshare.com/)

#### Size of dataset

- Storage quota per user : 20 BG
- Max file size: 20 GB
- <https://info.figshare.com/user-guide/account-limits/>

#### Licensing

Non-commercial licenses aren’t available by default on the free license, and you are not guaranteed to be able to obtain permission to use one : <https://info.figshare.com/user-guide/figshare-policies/#copyright>

#### Privacy and anonymity

Anonymity is possible as the user name is not visible, and author name is editable.

Contrary to Zenodo, it is possible to share draft datasets that can be accessible without the need for the reviewer to create a user account  (through the use of private links), while also not being discoverable.

### Google or Dropbox (personal/anonymous accounts)

This option can be considered when there can be no compromise of privacy and anonymity. The UI/UX is easy to manage, but if your dataset is too large to be moved out of the cluster storage it’s in, you will have to upload it using the corresponding API.

Be sure to try it out with a smaller file first.

- [Google API to upload programmatically](https://developers.google.com/drive/api/guides/manage-uploads#python)
- [Dropbox API to upload programmatically](https://www.dropbox.com/developers/documentation/http/documentation)

#### Size of dataset

Limited by account subscription, which is likely necessary for any substantially large datasets.

- [Google Drive pricing](https://one.google.com/about/plans?g1_landing_page=0)
- [Dropbox pricing](https://www.dropbox.com/plans/storage)

#### Licensing

No restrictions of license choice, but must be added manually (either as a file or your dataset’s metadata).

#### Privacy and anonymity

Anonymity is possible, but only by creating an new/anonymous account that can’t be linked back to you. This is because the user name used to upload the dataset will be visible by the person downloading it.

The download links are truly private however, since they are available only through the links and not *discoverable*, either via search engines
