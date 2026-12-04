# BuildCoach

Language: **Python 3.12** (3.11 or newer), with OpenCV and NumPy.

**Live demo:** [https://harry0052.github.io/buildcoach/](https://harry0052.github.io/buildcoach/)

Secondary demo (same report, hosted separately): [https://buildcoach-demo.harrymalhi.chatgpt.site/](https://buildcoach-demo.harrymalhi.chatgpt.site/)

[![CI](https://github.com/Harry0052/buildcoach/actions/workflows/ci.yml/badge.svg)](https://github.com/Harry0052/buildcoach/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg)](pyproject.toml)

BuildCoach checks visible tag evidence for one non-load-bearing cardboard practice kit, the Desk Ledge, and asks for a named view when that evidence is missing. A passing result is not proof that a part is fastened or that the stand can hold weight.

## Measured on three real photographs

On the committed 360×274 crop of a printed calibration board ([Jasprabhjit Mehami, MIT](docs/data-sources.md)), OpenCV `DICT_4X4_50` decodes **22** tags. Their mean sides run from **26.6 px to 36.6 px**. The kit scores a tag only at **48 px** or larger, so **0 of 22** decoded tags are large enough to score. The same dictionary decodes **0** tags in two photographs of a cardboard laptop stand ([Wagner Tamanaha, CC BY-SA 2.0](docs/data-sources.md)), rejects **23** square candidates, and completes **0 of 6** kit checks. The page reads these counts from the report the checker writes. They are locked by `tests/test_public_gallery.py`.

This is not a pose-accuracy benchmark. No independent corner ground truth ships with these three files, so there is no pixel-error or false-positive rate to publish. Details, licenses, and the row count (3 photograph records) are in [docs/data-sources.md](docs/data-sources.md) and [docs/validation.md](docs/validation.md).

![First screen of the evidence bench, showing that 0 of 22 decoded tags on a real printed board meet the 48 px scoring floor](docs/images/demo-desktop.png)

The calibration board is not an assembly. The public viewer does not accept uploads. Positive completion of this custom kit on a real photograph of the kit has not been measured.

## Run it locally

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
make demo
```

Open <http://127.0.0.1:8000>. To preview the GitHub Pages base path, run `make demo-base` and open <http://127.0.0.1:8000/buildcoach/>. Asset URLs are relative, so the same files work at the site root and under `/buildcoach/`.

For your own photographs of the fixed Desk Ledge kit, use the loopback upload page:

```sh
python -m buildcoach serve --port 8765
```

The printable tagged kit guide is [src/buildcoach/fixtures/guide/desk-ledge.svg](src/buildcoach/fixtures/guide/desk-ledge.svg). Do not use the tool to verify other models, load capacity, torque, hidden conditions, electrical or machinery assembly, or safety.

## How it works

```mermaid
flowchart LR
  A[Photo] --> B[Normalize image and detect ArUco IDs]
  B --> C[Classify view and measure relative tag geometry]
  C --> D[Evidence status and requested angle]
  D --> E[Text report and visual overlay]
```

Each rule can be supported, visibly mismatched, missing usable evidence, or need a retake when clean views conflict. The [architecture](docs/ARCHITECTURE.md) and [data contract](docs/data-contract.md) describe the Python core.

## Tests

`make verify` checks Ruff, runs pytest with coverage, and rebuilds the gallery. Original synthetic cases are regression tests only. On those fixtures the acceptance gates are 0 occluded completions, 0 contradictory completions, and 3 of 3 clear correct completions. Those gates are not observations about the three real photographs.

The Pages workflow uses `actions/configure-pages`, `actions/upload-pages-artifact`, and `actions/deploy-pages`. It publishes when **Settings → Pages → Source** is **GitHub Actions**. The project site is [https://harry0052.github.io/buildcoach/](https://harry0052.github.io/buildcoach/).

## Contribute and license

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Changes](CHANGELOG.md) · [Third-party notices](THIRD_PARTY_NOTICES.md).

Software is MIT. The example photographs keep their [separate licenses](docs/data-sources.md).
