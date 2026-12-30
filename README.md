# Python tests and security scans in GitHub Actions

A green [workflow run](https://github.com/seaboose/security-ci-assignment/actions/workflows/security-ci.yml) can still contain a security finding or a failed scan. I set [both scan steps](.github/workflows/security-ci.yml) to `continue-on-error: true`. Check their logs for details.

| Check | What it examines | Can it fail the job? |
| --- | --- | --- |
| pytest | [Two tests](tests/test_app.py) for [username cleanup](src/app.py) and rejection of blank input | Yes |
| pip-audit | [Pinned packages](requirements.txt) and their dependencies for known vulnerabilities | No |
| Bandit | Code in `src/` for medium or higher severity findings | No |

The [coursework walkthrough](https://seaboose.me/#sdn-checks) shows two earlier builds using [Safety](https://github.com/seaboose/security-ci-assignment/blob/34621158a03231c45ee1cb65d9a97df40a8bfa6f/.github/workflows/security-ci.yml). Safety and pip-audit use different advisory databases, so I wouldn’t compare their finding counts directly.

## Run the two tests locally

With Python 3.10 or later, run this command from the repository root. The tests use only the standard library.

```sh
python -m unittest discover -s tests -v
```
