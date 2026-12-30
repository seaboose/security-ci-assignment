# A failed unit test stops the CI job. Scan failures don’t.

A failed unit test stops this [GitHub Actions job](.github/workflows/security-ci.yml) before either security scan runs. I set `continue-on-error: true` on both scans, which means a green job can still hide a finding or a scanner failure. Check the individual steps in the [run logs](https://github.com/seaboose/security-ci-assignment/actions/workflows/security-ci.yml).

The [tests](tests/test_app.py) cover two inputs to the [username normalizer](src/app.py). It must return `"adalovelace"` for `"  AdaLovelace  "` and raise `ValueError` for a name made up of spaces and tabs.

| Check | What it examines | Can it fail the job? |
| --- | --- | --- |
| pytest | The two examples above | Yes |
| pip-audit | [Pinned packages](requirements.txt) and their dependencies for known vulnerabilities | No |
| Bandit | Python source in `src/` for medium or higher severity findings | No |

The two builds in my [coursework walkthrough](https://seaboose.me/#sdn-checks) used [Safety](https://github.com/seaboose/security-ci-assignment/blob/34621158a03231c45ee1cb65d9a97df40a8bfa6f/.github/workflows/security-ci.yml). After Safety deprecated its `check` command, I switched to pip-audit. It uses a different advisory database, so I wouldn’t compare the finding counts directly.

## Run the two tests locally

The tests only need the standard library. Run this command from the repository root with Python 3.10 or newer.

```sh
python -m unittest discover -s tests -v
```
