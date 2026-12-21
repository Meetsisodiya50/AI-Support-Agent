# Contributing

1. Open an issue describing the problem or proposed improvement without sharing credentials or customer data.
2. Create a branch and keep changes focused. Preserve original copyright and course-fixture attribution; confirm rights before contributing third-party assets.
3. Add offline regression tests for changed behavior. Run `python -m unittest discover -s tests -v` and `python -m compileall -q main.py lambda tests`.
4. Explain the changes, limitations, and tests in a pull request. Clearly distinguish mocked, offline, and live AWS results.
5. Never commit real AWS settings, private evidence, or secrets. Review the staged diff and follow SECURITY.md.

By contributing, you confirm that you have the right to submit the contribution under the applicable license.
