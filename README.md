# Python security checks in GitHub Actions

For this class assignment I wrote two [tests](tests/test_app.py) for a [username normalizer](src/app.py). `"  AdaLovelace  "` should come back as `"adalovelace"`. A name made up of spaces and tabs should raise a `ValueError`.

The [workflow](.github/workflows/security-ci.yml) runs on pushes and pull requests. If either test fails, the job stops before the scans.

| Check | What it examines | Can it fail the job? |
| --- | --- | --- |
| pytest | The two examples above | Yes |
| pip-audit | [Pinned packages](requirements.txt) and their dependencies for known vulnerabilities | No |
| Bandit | Python source in `src/` for medium or higher severity findings | No |

I left both scans advisory for the assignment. With `continue-on-error: true`, the job can stay green even if a scanner finds a problem or fails to run. Open both scan steps in the [run logs](https://github.com/seaboose/security-ci-assignment/actions/workflows/security-ci.yml) to check the results.

The two builds in my [coursework walkthrough](https://seaboose.me/#sdn-checks) used [Safety](https://github.com/seaboose/security-ci-assignment/blob/34621158a03231c45ee1cb65d9a97df40a8bfa6f/.github/workflows/security-ci.yml). After Safety deprecated its `check` command, I switched to pip-audit. It uses a different advisory database, so I wouldn’t compare the finding counts directly.

## Run the two tests locally

The tests only need the standard library. Run this command from the repository root with Python 3.10 or newer.

```sh
python -m unittest discover -s tests -v
```
