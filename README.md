<h1 align="center">Nurunnobe Jisan</h1>

<p align="center">
  <b>Search + AI for Bangla: SEO/GEO tools, open Bengali NLP, serverless tooling, and Flutter apps — from Dhaka 🇧🇩</b>
</p>

<p align="center">
  <a href="https://github.com/nurunnobejisan/nurunnobejisan/actions/workflows/ci.yml"><img src="https://github.com/nurunnobejisan/nurunnobejisan/actions/workflows/ci.yml/badge.svg" alt="CI" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-22c55e" alt="License: MIT" /></a>
  <a href="https://www.linkedin.com/in/nurunnobe/"><img src="https://img.shields.io/badge/LinkedIn-nurunnobe-0A66C2?logo=linkedin&logoColor=white" alt="LinkedIn" /></a>
  <a href="https://twitter.com/nurunnobejisan"><img src="https://img.shields.io/badge/X-@nurunnobejisan-000000?logo=x&logoColor=white" alt="X" /></a>
</p>

Two tracks, one bridge: people in Bangladesh search Google and ChatGPT in Banglish, so I build open Bengali NLP infrastructure alongside measurable SEO & GEO engineering tools. Every metric in my repositories follows one rule: **measure, label, or leave blank**—no fabricated rankings or benchmarks.

## Public Repository Portfolio (12 Repositories)

### 1. SEO & GEO Engineering

| Repository | Stack | Architecture & Highlights | Status |
| --- | --- | --- | --- |
| [**SEO-Studio**](https://github.com/nurunnobejisan/SEO-Studio) | TypeScript, Next.js 14, Python, Chrome MV3 | 11-dimension SEO/GEO audits, six vertical packs, SSRF-guarded crawler, FastAPI bridge, HTML/PDF/CSV/PPTX exports | [![CI](https://github.com/nurunnobejisan/SEO-Studio/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/SEO-Studio/actions/workflows/ci.yml) |
| [**seo-studio-wp**](https://github.com/nurunnobejisan/seo-studio-wp) | PHP, WordPress | Companion plugin: `/llms.txt` endpoint, JSON-LD schema emitter, AI crawler `robots.txt` policy, Bangla Unicode slug preservation | [![CI](https://github.com/nurunnobejisan/seo-studio-wp/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/seo-studio-wp/actions/workflows/ci.yml) |
| [**seo-visibility-report**](https://github.com/nurunnobejisan/seo-visibility-report) | Python, Flask, `python-pptx` | Bounded crawler + Excel/PDF parser turning keyword & site data into branded PPTX decks + `X-Report-Summary` JSON | [![CI](https://github.com/nurunnobejisan/seo-visibility-report/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/seo-visibility-report/actions/workflows/ci.yml) |

### 2. Bangla NLP & AI Agents

| Repository | Stack | Architecture & Highlights | Status |
| --- | --- | --- | --- |
| [**BanglaTau**](https://github.com/nurunnobejisan/BanglaTau) | Python, Pydantic | Executable tool-calling benchmark across 4 synthetic domains (`mfs`, `fcommerce`, `bank`, `telecom`), C0–C3 conditions, SHA-256 DB-state grading (`192/192` oracle tasks pass) | [![CI](https://github.com/nurunnobejisan/BanglaTau/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/BanglaTau/actions/workflows/ci.yml) |
| [**niyom**](https://github.com/nurunnobejisan/niyom) | Python, FastAPI, SQLite FTS5, MCP | Time-aware knowledge graph of Bangladesh Bank & BFIU circulars with Bangla/Bijoy extraction, amendment chains, REST API, and stdio `niyom-mcp` server | [![CI](https://github.com/nurunnobejisan/niyom/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/niyom/actions/workflows/ci.yml) |
| [**banglish-normalizer**](https://github.com/nurunnobejisan/banglish-normalizer) | Python (zero runtime deps) | Detection, lexicon/phonetic transliteration, and Unicode/digit normalization for Banglish & Bangla search/RAG (`640/640` bundled pair accuracy) | [![CI](https://github.com/nurunnobejisan/banglish-normalizer/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/banglish-normalizer/actions/workflows/ci.yml) |

### 3. Serverless & Backend Tooling

| Repository | Stack | Architecture & Highlights | Status |
| --- | --- | --- | --- |
| [**lambda-afterwork**](https://github.com/nurunnobejisan/lambda-afterwork) | Python, FastAPI, Mangum, Flake8 | AWS Lambda `INVOKE`-only internal extension draining post-response tasks + AST checker (`AW001`–`AW004`) catching patterns that silently drop work | [![CI](https://github.com/nurunnobejisan/lambda-afterwork/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/lambda-afterwork/actions/workflows/ci.yml) |
| [**repo-pulse-api**](https://github.com/nurunnobejisan/repo-pulse-api) | TypeScript, Node.js 20 | Zero-dependency GitHub App server: constant-time HMAC SHA-256 webhook log + short-lived RS256 installation tokens for repo pulse metrics | [![CI](https://github.com/nurunnobejisan/repo-pulse-api/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/repo-pulse-api/actions/workflows/ci.yml) |

### 4. Flutter Mobile Apps & Profile

| Repository | Stack | Architecture & Highlights | Status |
| --- | --- | --- | --- |
| [**bangla-habit-tracker**](https://github.com/nurunnobejisan/bangla-habit-tracker) | Dart, Flutter, SQLite (`sqflite`) | Bangla-first habit tracker with recurring schedules, calendar views, `get_it` DI, and time-of-day theming | [![CI](https://github.com/nurunnobejisan/bangla-habit-tracker/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/bangla-habit-tracker/actions/workflows/ci.yml) |
| [**flutter-math-toolkit**](https://github.com/nurunnobejisan/flutter-math-toolkit) | Dart, Flutter, BLoC, Dio | Multi-difficulty math quizzes, BMI & age calculators, and unit/currency converters | [![CI](https://github.com/nurunnobejisan/flutter-math-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/flutter-math-toolkit/actions/workflows/ci.yml) |
| [**bangla-recipe-app**](https://github.com/nurunnobejisan/bangla-recipe-app) | Dart, Flutter, Provider | Structured JSON Bangla dish browser with category filters, cooking timers, and optional Firestore sync | [![CI](https://github.com/nurunnobejisan/bangla-recipe-app/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/bangla-recipe-app/actions/workflows/ci.yml) |
| [**nurunnobejisan**](https://github.com/nurunnobejisan/nurunnobejisan) | GitHub Actions, Markdown | Profile README, automated metrics SVG pipeline, and ecosystem directory | [![CI](https://github.com/nurunnobejisan/nurunnobejisan/actions/workflows/ci.yml/badge.svg)](https://github.com/nurunnobejisan/nurunnobejisan/actions/workflows/ci.yml) |

## Ecosystem Architecture

```mermaid
flowchart LR
    BN["banglish-normalizer"] -->|Text Normalization| BT["BanglaTau (Agent Benchmark)"]
    BN -->|Query Normalization| NY["niyom (BB Circulars Graph + MCP)"]
    SEO["SEO-Studio (Next.js + MV3 + Python)"] -->|WordPress Bridge| WP["seo-studio-wp"]
    SEO -->|PPTX Pipeline| VIS["seo-visibility-report"]
    AW["lambda-afterwork"] -->|Post-Response Drain| NY
    PULSE["repo-pulse-api"] -->|GitHub Pulse| SEO
```

## Quickstart & Repository Structure

```bash
git clone https://github.com/nurunnobejisan/nurunnobejisan.git
cd nurunnobejisan
```

```text
nurunnobejisan/
├── README.md                  # GitHub profile landing page & 12-repo directory
├── PROFILE_EXTRAS.md          # Bio, pinned-repo checklist & profile configuration notes
├── metrics/metrics.svg        # Scheduled GitHub activity metrics graphic
├── CONTRIBUTING.md            # Contribution & verification notes
├── LICENSE                    # MIT License
└── .github/workflows/         # CI validation, metrics SVG & blog-post workflows
```

## Now & Rules I Work By

- Shipping the two-track stack (SEO/GEO engineering + open Bengali NLP) in small, reviewed PRs (**Dec 2026 – Nov 2027** public build challenge).
- **Measure, label, or leave blank** — no invented numbers, rankings, or citations.
- **Public/synthetic data only** — no employer or client code, and secrets strictly from environment variables.

## Contributing & Open Good First Issues

Contributions are welcome across the ecosystem! Especially check out open **`good first issue`** tasks on:
- [**BanglaTau**](https://github.com/nurunnobejisan/BanglaTau/labels/good%20first%20issue) — add Banglish spelling variants, write 5 synthetic tasks, translate docs, or submit model runs.
- [**lambda-afterwork**](https://github.com/nurunnobejisan/lambda-afterwork/labels/good%20first%20issue) — improve late-registration errors, add plain SAM handler examples, or add checker test cases.
- [**niyom**](https://github.com/nurunnobejisan/niyom/labels/good%20first%20issue) — verify extracted relations or add topic keywords.

Issues in Bangla (`বাংলা`) are always welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and [MIT License](LICENSE).

## Contact

[LinkedIn](https://www.linkedin.com/in/nurunnobe/) · [X](https://twitter.com/nurunnobejisan) · [Facebook](https://www.facebook.com/nurunnobejisan) · [Instagram](https://www.instagram.com/nurunnobejisan/) · [Fiverr](https://www.fiverr.com/nurunnobejisan)
