# Contributing

This repository hosts the GitHub profile README and automated metrics configuration for [`nurunnobejisan`](https://github.com/nurunnobejisan).

## Local Verification

Ensure all repository URLs and Markdown files are well-formed:

```bash
python3 - <<'EOF'
from pathlib import Path
readme = Path("README.md").read_text(encoding="utf-8")
for repo in [
    "nurunnobejisan", "BanglaTau", "SEO-Studio", "seo-studio-wp",
    "seo-visibility-report", "niyom", "banglish-normalizer",
    "lambda-afterwork", "repo-pulse-api", "bangla-habit-tracker",
    "flutter-math-toolkit", "bangla-recipe-app",
]:
    assert f"nurunnobejisan/{repo}" in readme, f"Missing {repo}"
print("All 12 public repositories verified in README.md")
EOF
```

For code contributions, browse open [`good first issue`](https://github.com/nurunnobejisan/BanglaTau/labels/good%20first%20issue) items on `BanglaTau` and `lambda-afterwork`.
