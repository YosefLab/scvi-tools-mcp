# scvi-colab

```bash
pip install scvi-colab
```

```python
from scvi_colab import install

# default
install()

# from a GitHub branch
install(branch="1.2.x")

# A specific PyPI version
install(version="1.2.2")
```

scvi-tools is part of the scverse® project ([website](https://scverse.org),
[governance](https://scverse.org/about/roles)) and is fiscally sponsored by [NumFOCUS](https://numfocus.org/).
If you like scverse® and want to support our mission,
please consider making a tax-deductible [donation](https://numfocus.org/donate-to-scverse)
to help the project pay for developer time, professional services, travel, workshops,
and a variety of other needs.

<!-- markdownlint-disable MD033 -->

<div align="center">
<a href="https://numfocus.org/project/scverse">
  <img
    src="https://raw.githubusercontent.com/numfocus/templates/master/images/numfocus-logo.png"
    width="200"
>
</a>
</div>
<!-- markdownlint-enable MD033 -->

Copyright (c) 2025, Yosef Lab, Weizmann Institute of Science

---

# SCVI-COLAB INSTALL — API Reference

**Function:** `scvi_colab._core.install`

**Signature:** `install(version: 'str | None' = None, branch: 'str | None' = None, run_outside_colab: 'bool' = False, for_tutorials: 'bool' = True, unfixed: 'bool' = False) -> 'None'`

## Docstring

Install scvi-tools in Google Colab.

By default this installs the latest release of scvi-tools.

Parameters
----------
version
    The version to use to install from PyPI. Defaults to latest
    version.
branch
    The GitHub branch to use to install directly from GitHub.
    Defaults to official installation. When not None, uses that
    branch.
run_outside_colab
    Override to run install function outside of Google Colab.
for_tutorials
    Whether to install scvi-tools[tutorials] which consist of many
    more packages to install and thus will add time.
unfixed
    Only run the scvi-tools installation part and bypass specific
    fixes that are pinned in this function.
