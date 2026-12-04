# Validation record — 2026-12-04

10 項 Python 測試；合成政策比較指令通過.

Reproduced from a fresh standalone copy with the documented commands, using only the files below and installed compiler/runtime tools. No private repository, API key, vendor source, production data, external network service, physical board, or original Git history was required.

Python 3.12.10; Node 24.22.1.

## `python policy_check.py examples/policy.json examples/snapshot.json`

Exit code: 0

```text
{
  "mode": "review-only",
  "remote_write": false,
  "human_review_required": true,
  "missing_branches": [],
  "default_matches_stable": true,
  "policy_matches_snapshot": true
}
```

## `python -m unittest discover -s tests -v`

Exit code: 0

```text
test_cli_readonly_success_and_drift (test_policy.PolicyTests.test_cli_readonly_success_and_drift) ... ok
test_duplicate_json_keys (test_policy.PolicyTests.test_duplicate_json_keys) ... ok
test_invalid_names (test_policy.PolicyTests.test_invalid_names) ... ok
test_matching_snapshot_still_requires_human_review (test_policy.PolicyTests.test_matching_snapshot_still_requires_human_review) ... ok
test_missing_branch (test_policy.PolicyTests.test_missing_branch) ... ok
test_only_synthetic_snapshots (test_policy.PolicyTests.test_only_synthetic_snapshots) ... ok
test_role_collisions_and_prefixes (test_policy.PolicyTests.test_role_collisions_and_prefixes) ... ok
test_snapshot_structure (test_policy.PolicyTests.test_snapshot_structure) ... ok
test_unknown_fields_and_mode (test_policy.PolicyTests.test_unknown_fields_and_mode) ... ok
test_wrong_default (test_policy.PolicyTests.test_wrong_default) ... ok

----------------------------------------------------------------------
Ran 10 tests in 0.024s

OK
```

## Tested input SHA-256

The generated validation documents are excluded from this input list to avoid self-referential hashes. The release review separately hashes every delivered file, including these records.

| File | SHA-256 |
| --- | --- |
| `.gitignore` | `23f7bbc6ad34b21773a971d77f43a48e638cf88c8e6323342080359c659d628e` |
| `README.md` | `12fb36cd5a15b7b47e880996822fe8a85eb70c96982aabf7ca40898796711af7` |
| `SOURCES.md` | `6549e22d933f3d7ac83093164184c7335f7f8e5778ced14bc7c0f065adf1330e` |
| `examples/policy.json` | `5c6d67087eb532a647294546bb66576c90f0f86711d98e775a5b6515f7b07fe3` |
| `examples/snapshot.json` | `82e16c5cad52251df73726bd642e5d1e7f493c21a102e06977beeb823ce40434` |
| `policy_check.py` | `44c54919c3f66ce4eeb946557dbcd848f3ff336595f982ac0640ba147c27314c` |
| `tests/test_policy.py` | `f9ad9647f92dc4f310eb5302957f87d5edd528db8ef6a784dd5970acf19287c6` |

[Machine-readable record](validation.json)
