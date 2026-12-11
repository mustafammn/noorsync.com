# E2E tests

Requires Python Playwright and axe-core (`npm i axe-core` in /tmp).

```bash
python3 tests/serve.py .  &        # serves the site like GitHub Pages on :8766
python3 tests/test_site.py         # 118 checks: pages, links, a11y, form, mobile, 404
```
