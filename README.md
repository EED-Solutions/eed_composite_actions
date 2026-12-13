# EED GitHub Actions

This repository contains versioned composite GitHub Actions used by the EED
reusable workflows.

## Supported interface

Generated package repositories should call reusable workflows from
[`eed_reusable_workflows`](https://github.com/EED-Solutions/eed_reusable_workflows).
Those workflows own job orchestration and pin the action versions they use.

Composite actions in this repository are available for exceptional cases where
a consumer needs to compose a custom job. Direct action users own their job
setup, matrix, and action-version pin.

## Actions

- `checkout_code`
- `install_duckdb`
- `install_uv`
- `pytests`
- `pytests_cov`
- `ruff`
- `set_up_py_env`

The task actions (`pytests`, `pytests_cov`, and `ruff`) use upstream setup
actions directly. They do not call other EED actions, avoiding nested
same-repository version references.

## Testing changes

Pull-request CI invokes the local actions from this checkout:

- Ruff runs against this repository.
- Pytest runs on Python 3.12 and 3.13.
- Coverage runs on Python 3.13 against the fixture package.
- YAML manifests and workflows are parsed for syntax errors.

This validates the candidate action code before release. The first workflow
release that adopts a new action version should still be exercised through the
generated canary repository.

## Releasing actions

Action versions are independent from reusable-workflow versions. Use immutable
semantic-version tags without a `v` prefix. The `eed_composite_actions`
version `0.1.0` release may be consumed by a
separately versioned `eed_reusable_workflows` release.

1. Make and review changes; require the action repository's pull-request CI
   to pass. It invokes the actions from the current checkout, so the changed
   composite action code is exercised before it is tagged.
2. Merge to `main` and verify CI passes there.
3. If the action needs an independent downstream test, create an immutable
   candidate tag (for example, `0.1.1-rc.1`) and test it before creating the
   stable action tag. Never move or reuse tags.
4. Publish the stable action tag on the tested commit.
5. Update the action pin in `eed_reusable_workflows`. Release that workflow
   change through its own candidate/canary process, then promote the stable
   workflow tag.

Workflow-only changes do not require a new action version or an action-pin
change.
