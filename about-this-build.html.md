# About this build

This documentation was built on **2026-12-28 06:12 UTC** from commit ce39230 on branch master, for **shaded 0.1.9** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.1.9) is behind the latest release on PyPI (0.1.10): `pip install shaded` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | ce392302b0375bd19bbc64f38835039ff88cbb68 |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/shaded         |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/shaded                                                                 |
| Run          | 52237188344                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | ce392302b0375bd19bbc64f38835039ff88cbb68 (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.36  |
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

Latest release: 0.1.10, newer than the documented version (0.1.9).

## Reproduce

```bash
git clone https://github.com/i2mint/shaded && cd shaded
git checkout ce392302b0375bd19bbc64f38835039ff88cbb68
pip install "epythet==0.2.36"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).
