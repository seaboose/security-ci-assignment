# Python security checks in GitHub Actions

What does a green build actually tell me? In this assignment I used a [username normalizer](src/app.py) to compare required tests with advisory security checks.

The [workflow](.github/workflows/security-ci.yml) runs on pushes and pull requests. In the [tests](tests/test_app.py), `"  AdaLovelace  "` must become `"adalovelace"` and whitespace alone must raise a `ValueError`. If either test fails, the job fails before the scans run.

| Check | What it examines | Can it fail the job? |
| --- | --- | --- |
| pytest | The two examples above | Yes |
| Safety | [Pinned dependencies](requirements.txt) for known vulnerabilities | No |
| Bandit | Python source in `src/` for medium or higher severity findings | No |

Both scans use `continue-on-error: true`. A green job can still contain a finding or a scanner error. I would open the [run logs](https://github.com/seaboose/security-ci-assignment/actions/workflows/security-ci.yml) and check that each scan finished before interpreting its results.

## Run the two tests locally

The tests only need the standard library. Run this command from the repository root with Python 3.10 or newer.

```sh
python -m unittest discover -s tests -v
```
