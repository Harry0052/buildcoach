# BuildCoach

[![Live demo](https://img.shields.io/badge/live-demo-146759)](https://buildcoach-demo.harrymalhi.chatgpt.site/)
[![CI](https://github.com/Harry0052/buildcoach/actions/workflows/ci.yml/badge.svg)](https://github.com/Harry0052/buildcoach/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version 0.1.0](https://img.shields.io/badge/version-0.1.0-blue.svg)](CHANGELOG.md)
[![Coverage report](https://img.shields.io/badge/coverage-CI%20artifact-595d70.svg)](https://github.com/Harry0052/buildcoach/actions/workflows/ci.yml)

Check the visible tag evidence for one non-load-bearing cardboard practice kit,
the Desk Ledge, and request a specific view when the evidence is missing.

**[Open the live evidence bench](https://buildcoach-demo.harrymalhi.chatgpt.site/).**
Choose a kit check, add a second real photograph and see why an unrelated
untagged cardboard stand cannot be verified. Then inspect a real calibration
photograph with its measured pixel corners. The calibration board is not an
assembly and the public viewer does not accept uploads.

## Run it locally

With Python 3.12, create an environment and install the development extras:

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
```

Then run `make demo` and open <http://127.0.0.1:8000>. The gallery is built
locally from the same three source-licensed photographs, with no network
access or model runtime needed after dependency setup.

For your own photographs of the fixed Desk Ledge kit, use the loopback upload
page:

```sh
python -m buildcoach serve --port 8765
```

The result includes the tag overlay and accompanying text. The printable tagged
kit guide is [here](src/buildcoach/fixtures/guide/desk-ledge.svg). Do not use
the tool to verify other models, load capacity, torque, hidden conditions,
electrical or machinery assembly, or safety.

## How it works

```mermaid
flowchart LR
  A[Photo] --> B[Normalize image and detect ArUco IDs]
  B --> C[Classify view and measure relative tag geometry]
  C --> D[Evidence status and requested angle]
  D --> E[Text report and visual overlay]
```

Each rule can be supported, visibly mismatched, missing usable evidence, or need
a retake when clean views conflict. A passing visual result is not proof that
parts are attached or that the stand can hold weight. The [architecture](docs/ARCHITECTURE.md)
and [data contract](docs/data-contract.md) describe the Python/OpenCV/NumPy core.

## Tests and release

`make verify` checks Ruff format/lint, runs pytest with coverage and rebuilds the
gallery. Original synthetic cases are regression tests only; they are not displayed
as real observations. See [data provenance](docs/data-sources.md) and
[validation scope](docs/validation.md). Positive completion for this custom kit
has not been validated on real photos.

The Pages workflow builds from `main` when **Settings → Pages → Source** is set to
**GitHub Actions**. The free static demo linked above can be used without that
setting. The public viewer is desktop and mobile web; optional vision-language
and WebXR modes are out of scope for this release.

## Contribute and license

[Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) ·
[Changes](CHANGELOG.md) · [Third-party notices](THIRD_PARTY_NOTICES.md).
Software is MIT; the example photos retain their [separate licenses](docs/data-sources.md).
