# About this build

This documentation was built on **2026-12-23 19:10 UTC** from commit a78f085 on branch master, for **shaded 0.1.8** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.8) is behind the latest release on PyPI (0.1.9): `pip install shaded` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | a78f085145e8c9c27a2b8785d7ec7933a6f87dcf |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/shaded         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/shaded                                                                 |
| Run          | 51415002881                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | a78f085145e8c9c27a2b8785d7ec7933a6f87dcf (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #933331                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.1.9, newer than the documented version (0.1.8).

## Reproduce

```bash
git clone https://github.com/i2mint/shaded && cd shaded
git checkout a78f085145e8c9c27a2b8785d7ec7933a6f87dcf
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
