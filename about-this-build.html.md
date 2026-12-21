# About this build

This documentation was built on **2026-12-21 09:34 UTC** from commit 4292d18 on branch master, for **shaded 0.1.7** (from pyproject.toml).

#### NOTE
Nothing suggests a mismatch: the tree was clean at the commit above, and the documented version is the one on PyPI.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 4292d1840a0fed7078c9fa893782d002cd4f3c0a |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/shaded         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/shaded                                                                 |
| Run          | 50770780056                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 4292d1840a0fed7078c9fa893782d002cd4f3c0a (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.26  |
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

Latest release: 0.1.7, the same as the documented version.

## Reproduce

```bash
git clone https://github.com/i2mint/shaded && cd shaded
git checkout 4292d1840a0fed7078c9fa893782d002cd4f3c0a
pip install "epythet==0.2.26"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
