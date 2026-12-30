# Dependency security note: Pillow CVE-2026-137940

## Status

Pillow's upstream fix for the ImageMath integer division/modulo overflow was merged in commit [f1d7ae17507a9131ee5f7599dd045a6ef4d40e08](https://github.com/python-pillow/Pillow/commit/f1d7ae17507a9131ee5f7599dd045a6ef4d40e08) through [Pillow PR #10641](https://github.com/python-pillow/Pillow/pull/10641).

At the time this note was written, the fixed commit is part of the upstream development branch and reports version `13.1.0.dev0`; a stable fixed PyPI release is not yet available. The project pins this exact immutable commit in `requirements.txt` rather than continuing to install the vulnerable Pillow 13.0.0 release.

## Why CI has a narrow audit exception

The advisory database classifies versions before 13.1.0 as affected. Since the fixed source commit still has development-version metadata (`13.1.0.dev0`), `pip-audit` reports CVE-2026-137940 even though the relevant upstream patch is present.

The CI audit suppresses only CVE-2026-137940. A dedicated regression test exercises the precise failing case from the upstream patch: ImageMath division and modulo of INT32_MIN by -1. All other reported vulnerabilities remain audit failures.

This is a temporary, evidence-based exception, not a claim that the advisory has been withdrawn or that the stable package release is available.

## Removal condition

When Pillow publishes a stable release containing this fix:

1. Replace the Git commit dependency with the stable PyPI version.
2. Remove `--ignore-vuln CVE-2026-137940` from the workflow.
3. Keep the regression test.
4. Regenerate and validate the dependency lockfile.
5. Confirm that `pip-audit` passes without exceptions.
