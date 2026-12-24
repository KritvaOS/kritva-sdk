# Build record: kritva-sdk 0.1.0rc1 (made before the tag exists)

| Property | Value |
|---|---|
| Package version | `0.1.0rc1` (PEP 440 pre-release; a preview, not a stable release) |
| Source commit | `347dd5fd9705593fe6896b36f8ad0cf483fddc10`, the merge of kritva-sdk #49 |
| Source tree | `c851f55cd35532f10a100115a6807b59d60beff2` |
| Tag | `v0.1.0rc1`: not created when this record was written (2026-12-24). The Owner creates it at the source commit under kritva-program D-241; this record does not say it exists |
| Status | Build evidence only. Nothing is published to PyPI or any other index, and no artifact is attached to a release |

This record states what building the source commit produces with the pinned tools of this repository. It was written
before the tag existed, from a build of the source commit itself, not of the commit that adds this file. A tag is
evidence, not closure authority (D-241 condition 7).

## How it was built

From a clean copy of the source commit (`git archive 347dd5fd9705593fe6896b36f8ad0cf483fddc10`), in a virtual
environment holding only the hash-pinned tools of [build-requirements.txt](build-requirements.txt):

```bash
python3 -m venv build-env
build-env/bin/python -m pip install --require-hashes -r release/build-requirements.txt
SOURCE_DATE_EPOCH=1700000000 build-env/bin/python -m build --no-isolation --outdir dist .
SOURCE_DATE_EPOCH=1700000000 build-env/bin/python release/normalise_sdist.py dist/kritva_sdk-0.1.0rc1.tar.gz
sha256sum dist/*
```

These are the commands and the `SOURCE_DATE_EPOCH` that `tests/packaging/test_packaging.py` uses.

## Hashes

| Artifact | SHA-256 |
|---|---|
| `kritva_sdk-0.1.0rc1-py3-none-any.whl` | `b78e50d52c4752ee1b34b34514f81eeafeb8d8d65c89bf16bf9d4fb8a87287db` |
| `kritva_sdk-0.1.0rc1.tar.gz` (after `normalise_sdist.py`) | `bbdf3fd010edee49adfe862d7d278dfd1674d0831ca0af8dc58e3eb30eca6e67` |

## Reproducibility

Three clean builds on 2026-12-24 gave byte-identical artifacts with the hashes above: two with Python 3.12.16 and
one with Python 3.13.18, all on Linux x86_64 with zlib 1.3. The CI packaging tests (`package-build`, Python 3.12.16
and 3.13.18) check that two builds of one revision are identical, but they do not compare against these hashes.
Builds on another platform or zlib version are not checked here; the source distribution's gzip stream is the
part most likely to differ.

## What this does not cover

- No tag, release or publication is created or claimed.
- The source commit's checks passed on `main` (11 check runs, 2026-12-23). This record adds no test.
- A later commit on `main`, including the one that adds this file, is not the source of these artifacts.
