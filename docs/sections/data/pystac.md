---
description: use this when you need to search satellite or aerial imagery by area and date, or describe your own geospatial dataset in a standard catalog.
---

# Finding and Cataloging Geospatial Data with STAC (pystac)

## What is STAC and pystac

[SpatioTemporal Asset Catalog (STAC)](https://stacspec.org/en) is a specification for
describing geospatial data, like satellite or aerial imagery, with a common JSON structure.
Each **Item** describes one asset (for example, a satellite scene) with its footprint,
acquisition date and links to the data files. Items are grouped into **Collections** and
**Catalogs**.

[PySTAC](https://pystac.readthedocs.io/en/stable/) is the Python library to read, create and
validate STAC objects. [pystac-client](https://pystac-client.readthedocs.io/en/stable/)
searches STAC APIs.

## Why and how can it be useful

- **Finding data:** many imagery providers, like the
    [Microsoft Planetary Computer](https://planetarycomputer.microsoft.com/), expose a STAC
    API. With `pystac-client`, you can search them by area, date and properties (for example,
    cloud cover) through the same interface, instead of learning each provider's portal.
- **Cataloging your own data:** describing your geospatial dataset as a STAC catalog makes
    it browsable with standard tools (QGIS, leafmap, STAC Browser) and easier for others to
    reuse.

## Links

### Documentation

- [Main Site](https://stacspec.org/en)
- [STAC Item spec](https://github.com/radiantearth/stac-spec/blob/master/item-spec/README.md)
- [Collection spec](https://github.com/radiantearth/stac-spec/blob/master/collection-spec/README.md)
- [Catalog spec](https://github.com/radiantearth/stac-spec/blob/master/catalog-spec/README.md)
- [STAC catalog/collections examples](https://github.com/stac-utils/stac-examples)
- [Planetary Computer examples](https://github.com/microsoft/PlanetaryComputerExamples)

### Tutorials

- [Pystac basics](https://stacspec.org/en/tutorials/1-read-stac-python/)
- [Creating a STAC Catalog using Python](https://stacspec.org/en/tutorials/2-create-stac-catalog-python/)
- [STAC with EO extension](https://stacspec.org/en/tutorials/3-create-stac-item-with-extension/)
- [USGS Basic tutorial](https://stac.astrogeology.usgs.gov/docs/tutorials/basicpython/)

### Tools

- [PySTAC](https://pystac.readthedocs.io/en/stable/) - Main tool for most STAC operations, including creation and validation
    - [Quickstart](https://pystac.readthedocs.io/en/stable/quickstart.html)
- [pystac-client](https://pystac-client.readthedocs.io/en/stable/) - Search STAC APIs by area, date and properties
    - [Usage](https://pystac-client.readthedocs.io/en/stable/usage.html)
- [STAC Tools](https://stactools-packages.github.io/)
    - [STAC-Validator](https://github.com/stac-utils/stac-validator) - Other tool for stac validation
- [STAC Extensions](https://stac-extensions.github.io/)
    - [Label extension example](https://github.com/stac-extensions/label)
- [Leafmap](https://leafmap.org/) - For small sample visualization
    - [COG STAC](https://leafmap.org/notebooks/03_cog_stac/)
    - [STAC Search](https://leafmap.org/notebooks/64_stac_search/)
    - [Custom STAC](https://leafmap.org/notebooks/73_custom_stac/)
- [QGIS STAC Browser](https://stacspec.org/en/tutorials/2-intro-to-stac-api-browser-qgis-plugin/)
    - (Requires [QGIS](https://www.qgis.org/))
