# Runbook

How to check, release and maintain this integration. Everything here runs
from a checkout; nothing needs a live Home Assistant except the screenshots
([docs/README.md](docs/README.md)).

## Requires

- Home Assistant at least the release in `hacs.json` (`homeassistant`).
- A Terrier that answers `GET /api/token` with the token's `acts`, and has the
  **install its updates** box on its Integration page (2026-12-20), for the
  update entities' *Install* button. An older Terrier still works: the
  integration offers nothing more than before.

## Development

CI, `.github/workflows/validate.yml`, on every pull request and push to `main`:

| job | what it checks |
|---|---|
| hassfest | Home Assistant will load it |
| HACS action | HACS will offer it |
| Lint and tests | `ruff check`, `ruff format --check`, `pytest tests` (Home Assistant stood in for by `tests/hastub.py`) |
| oldest | every module imports on the Home Assistant `hacs.json` declares, on Python 3.13 (`OLDEST_PYTHON`), via `tools/import_all.py` |

`.github/workflows/security.yml` (pull requests, Mondays): gitleaks, and a
grep that fails on anything shaped like a Terrier token (`trr_…`).

The same locally (take ruff's version from `validate.yml`):

```sh
pip install ruff==0.14.14 pytest pyyaml aiohttp voluptuous
ruff check . && ruff format --check . && pytest tests -q
```

On the oldest Home Assistant, in a Python 3.13 virtualenv:

```sh
pip install "homeassistant==$(jq -r .homeassistant hacs.json)"
python tools/import_all.py
```

## Contract test

`contract/test_terrier_contract.py` runs the integration's own client
against the real Terrier. The Terrier's code is private, so it cannot run in
this repository's CI: copy it into a Terrier checkout and run it there, with
`TERRIER_HA` pointing at this checkout.

```sh
cp contract/test_terrier_contract.py <terrier>/tests/
cd <terrier> && TERRIER_HA=<terrier-ha> python -m pytest -q -o addopts= \
    tests/test_terrier_contract.py
```

## Release

1. Bump `version` in `custom_components/terrier/manifest.json`, in the pull
   request that changes the code.
2. Merge it, wait for CI on `main`.
3. Tag `vX.Y.Z` on that merge and publish a GitHub release: notes in French
   first, then English.

`hacs.json` has `zip_release: false`: HACS serves the tagged source, so the
tag is the release.

Raising the Home Assistant floor: change `homeassistant` in `hacs.json` and
`OLDEST_PYTHON` in `validate.yml` together (the oldest release must install
on that Python).

## Brand icon

`custom_components/terrier/brand/` holds the icon, made from a photograph by
`tools/make_brand_icon.py` (needs Pillow):

```sh
python tools/make_brand_icon.py nabaztag.jpg custom_components/terrier/brand
```

`nabaztag.jpg` is not in this repository. Home Assistant reads the icon from
that folder since 2026.3.
