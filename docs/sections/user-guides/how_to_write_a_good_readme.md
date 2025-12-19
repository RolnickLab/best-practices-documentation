# How to Write a Good Readme

## What a README should be

A good README is a balancing act.

You need to take into account the target audience;
what are the reasonable assumptions you can make about what they know and their technical knowledge?

It also needs to be as short as possible while being as complete as possible.

In our context, it should have the following sections:

## Sections

### Description / Overview

- What is this repository's purpose?
- Give some context to what the repository is doing
- If a library/package : say what it does (why should I use this library)
- If research/experiments
    - What is this repository trying to solve/prove/explore
    - What data/dataset is used
    - Article abstract can also be good

### How to install / How to get started

- What are the requirements (ex. do I need to install poetry, or some other tool? Specific python)
- How do I install the dependencies and the package/module?

If the repository aims to be a library used by others more than a repository that is
cloned, then the **How to install** section should be after the **How to use** section,
as most users will just want to know how to use it.

### How to use

#### For packages/libraries

- How can I use the library/package
    - How to install the library (ex. `pip install <package-name>`)
- Examples of use
- If complex, give an overview, then link to more in depth documentation

#### For experiments

- How to run the experiments
- How to customize the experiments
- Are there requirements to run the experiments?
    - CUDA version
    - Num. of CPU
    - Num. of GPU and memory
    - System memory
    - Storage capacity require
    - Where do I need to put the data/dataset?
    - etc.

### How to contribute / Developer's guide

- If this is a repository that aims to stay alive and keep growing, give some instructions on how people can contribute.

### Acknowledgements / Sources

- What is this work based on, or what made this repository possible.
    - Don't state the obvious, like Pytorch and Numpy.
    - Very specific research libraries, or repositories from previous publications are ok
- Good place to mention projects/libraries that where crucially influential to your project
- This section makes more sense in a research context, but can also have it's place in
    libraries and packages.

If your repository actually **contains** code from external sources, it should be
explicitly labeled as such and strictly separated from your code, i.e., keep them under different
namespaces (different folders in your package).

- If you forked the code from another repository, or used another project as a base that you
    extensively modified, explicitly say it and link to the original repository/authors,
    preferably near the top of the readme.

- Make sure the previous license is maintained and/or compatible with what is in your repository.

- Different sections of your code can have different, albeit compatible licenses, as long as they are
    kept separate.

    Ex.

    - `Repository-folder/`
        - `src/`
            - `my_module/`
                - `LICENSE_A.md`
            - `external_module/`
                - `LICENSE_B.md`

## Further documentation and examples

- [https://github.com/banesullivan/README](https://github.com/banesullivan/README) :
    Very good example. Comes with a list of example repositories and a template!
- The lab templates! [https://github.com/RolnickLab/lab-basic-template](https://github.com/RolnickLab/lab-basic-template)
    - They are on the verbose side of things, but their purpose is also to be somewhat thorough documentation.
- [https://dev.to/merlos/how-to-write-a-good-readme-bog](https://dev.to/merlos/how-to-write-a-good-readme-bog) :
    A longer blog post about writing READMEs
- Some of your favorite python libraries!
    - [https://github.com/pandas-dev/pandas](https://github.com/pandas-dev/pandas)
    - [https://github.com/pytorch/pytorch](https://github.com/pytorch/pytorch)
    - [https://github.com/psf/black](https://github.com/psf/black)
