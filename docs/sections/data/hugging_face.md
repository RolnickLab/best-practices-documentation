---
description: use this when you want to share a dataset publicly with a standard structure and a dataset card.
---

# Publishing Datasets on Hugging Face

## What is Hugging Face

The [Hugging Face Hub](https://huggingface.co/docs/hub/en/index) is a platform for hosting
and sharing machine learning datasets, models and demos. Each dataset is a Git-based
repository with a dataset card (its `README.md`) describing the content. Anyone can then
load it with the [`datasets`](https://huggingface.co/docs/datasets/en/index) Python library.

## Why and how can it be useful

It is the lab's recommended option for hosting publication datasets: it provides
versioning and generates Croissant metadata. See
[Hosting Datasets for Publications](../research-projects/hosting_datasets_for_publications.md#huggingface)
for how it compares to other hosting options.

If your repository follows the Hub's structure and naming conventions (linked below), the
Hub detects your splits and file formats automatically. Users can then preview the data in
the browser and load it with `load_dataset("<org>/<dataset-name>")`, without a custom
loading script.

## Links

- [Dataset repository structure](https://huggingface.co/docs/datasets/en/repository_structure)
- [How to fill the Dataset Card (README)](https://huggingface.co/docs/hub/en/datasets-cards)
- [Supported file formats](https://huggingface.co/docs/hub/datasets-adding#file-formats)
- [Data files configuration](https://huggingface.co/docs/hub/en/datasets-data-files-configuration)
    - [File names and Splits](https://huggingface.co/docs/hub/en/datasets-file-names-and-splits)
    - [Manual Configuration](https://huggingface.co/docs/hub/en/datasets-manual-configuration)
    - [Ex Image Dataset](https://huggingface.co/docs/hub/en/datasets-image)
- [Image datasets documentation (Essential reading for image datasets)](https://huggingface.co/docs/datasets/image_dataset#imagefolder)
- [Dataset examples](https://huggingface.co/datasets-examples)
- [Writing a dataset custom script (This is a last resort)](https://huggingface.co/docs/datasets/en/dataset_script)
    - [Custom Split generators](https://huggingface.co/docs/datasets/v3.6.0/en/package_reference/builder_classes#datasets.SplitGenerator)
