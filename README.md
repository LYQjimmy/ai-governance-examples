# AI Governance Examples

A local branch-policy comparison example using synthetic JSON. This is a newly written, bounded example, not the original central governance system.

## Features and technology

Python 3.11+ standard library; literal branch-name checks; duplicate and hierarchical role-conflict checks; required-branch/default-branch comparison; explicit human review. No PyYAML, Git installation, GitHub connection, token, registry, or account is required.

## Run the minimal example

Open a terminal in this directory:

```sh
python policy_check.py examples/policy.json examples/snapshot.json
python -m unittest discover -s tests -v
```

The sample returns `policy_matches_snapshot: true`, `remote_write: false`, and `human_review_required: true`. Exit codes: 0 match, 1 drift, 2 invalid/unreadable input. To reproduce drift, copy the synthetic snapshot to an ignored local folder and remove `tool/example` from `branches`; the tool reports that branch as missing. It only reads the two supplied files and prints a review result.

## Limits

The policy and branch names are invented for this example. The validator accepts a conservative ASCII subset of Git branch names, not every valid Git reference. It is not an authorization engine and does not create branches, enforce rulesets, run Git, or modify GitHub. Only snapshots explicitly labelled synthetic are supported. No private repository list, original branch policy, credentials, or workflow is included.

## Contributions

The project owner supplied the learning/product goals and review boundaries. This standalone example was newly implemented with Codex assistance during the portfolio preparation, including code, tests, and documentation. It is not evidence that the owner independently wrote every line or personally completed the new example's hardware acceptance.

## Source and licensing

See [SOURCES.md](SOURCES.md) for the file-level source review and technical references. No third-party code, images, audio, fonts, model files, or data are bundled. Compiler and runtime installations are external prerequisites, not redistributed components.

This independent example is licensed under the [MIT License](LICENSE). The license covers only the files released in this repository; it does not grant rights to the original private project or external reference material. Source provenance, AI-assistance disclosures, and validation limits remain as documented.

## Validation record

[TEST-RESULTS.md](TEST-RESULTS.md) records the exact tested input-file hashes and results. A passing software test covers the stated example only. The recorded tests precede this license/documentation update; executable code, sample inputs, and tests are unchanged.
