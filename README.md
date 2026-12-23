<h1 align="center">Nurunnobe Jisan</h1>

<p align="center">
  <b>BUILDING AI &amp; SEARCH INFRASTRUCTURE FOR BANGLA</b>
</p>

<p align="center">
  SEO Engineering · Bengali NLP · AI Agents · Open Source
</p>

<p align="center">Dhaka, Bangladesh</p>

![Profile banner](./assets/banner.svg)

---

## Engineering philosophy

- **Evidence over assumptions** — every claim is labelled `measured`, `estimated`, or `unavailable`; no fabricated numbers.
- **Privacy-first architecture** — no secrets in git; no hosted LLM egress by design; no client data uploaded.
- **Reproducible engineering** — frozen manifests, SHA-256 attestation, CI gates.
- **Transparent evaluation** — unmeasured cells say "unmeasured"; empty leaderboards stay empty.
- **Practical AI for Bangla & Banglish** — tools built for the languages and workflows of Bangladesh.
- **Clean, documented, maintainable code** — docs, tests, and limits with every project.

---

## Featured projects

### 1. [SEO-Studio](https://github.com/nurunnobejisan/SEO-Studio) — Universal SEO & GEO audit web app + Chrome MV3 extension

**Problem:** sites need one honest audit of technical SEO, structured data and AI-search readiness, without shipping data to a hosted LLM.

**How it works:** the studio crawls the target locally (zero egress contract), runs rule engines, and labels every finding `measured`, `estimated`, or `unavailable`. It produces a universal 11-dimension SEO/GEO audit, plus exports (HTML / PDF / CSV / PPTX), a Chrome MV3 extension, and self-healing CMS patch plans (WordPress / Shopify / Webflow / HTML).

**Key technical features:**

- Provenance labels (`measured` / `estimated` / `unavailable`) — no fabricated numbers.
- **Zero hosted-LLM egress** contract; offline own-model + deterministic fallback; no Anthropic / OpenAI / Gemini / Semrush request paths.
- Chrome MV3 extension, CMS patch plans, Bangla/Banglish SEO support, 580px/920px SERP pixel budgeting, JSON-LD intelligence.

**Tech stack:** TypeScript, Next.js (App Router), React, Tailwind CSS, Vitest; Python/FastAPI helpers; Supabase Postgres; Chrome Manifest V3.

**Repo:** https://github.com/nurunnobejisan/SEO-Studio · **Live demo:** https://seo-studio-one.vercel.app

**Status:** Version 5.0.0 · MIT · CI (Node + Python gates).

### 2. [BanglaTau](https://github.com/nurunnobejisan/BanglaTau) — Executable tool-calling benchmark for Bangla/Banglish agents

**Problem:** Bangla/Banglish customer-service agents need an **executable, policy-bound benchmark scored on final database state**, not prose questions.

**How it works:** synthetic domains (100% synthetic, blocklist-enforced) run through condition simulators (C0–C24) and are graded on final DB / workspace state plus formal pre-condition invariants. `uv run banglatau oracle --all` replays every root task offline.

**Key technical features:**

- **444 oracle-verified root tasks** across fictional domains + cross-domain; the launch core is the frozen **192-task `v1.0`** (`mfs` / `fcommerce` / `bank` / `telecom`).
- 2,871-task canonical suite is **experimental**; 28 frozen SHA-256 manifests.
- `pass^k` (k=1…4) scoring, language fidelity, failure taxonomy; model scores: not measured yet (honest empty leaderboard).
- Code MIT / data CC BY 4.0; CI-enforced decontamination + brand blocklist.

**Tech stack:** Python (3.10+) via uv; duckdb; SQLite (domain DBs); local Ollama smoke baselines; deterministic condition engine.

**Repo:** https://github.com/nurunnobejisan/BanglaTau · **Live demo / observatory:** https://nurunnobejisan.github.io/BanglaTau/

**Status:** Package 21.0.0; launch scope = frozen 192-task v1.0 core; everything else experimental.

### 3. [Niyom](https://github.com/nurunnobejisan/niyom) — Time-aware knowledge graph for Bangladesh Bank circulars

**Problem:** Bangladesh Bank circulars amend and repeal earlier ones; answering "what is the rule today?" means tracing PDFs in Bangla and English by hand.

**How it works:** a polite crawler (robots.txt honoured, ≥3 s between requests) extracts text from public BB/BFIU PDFs, builds a metadata graph with effective dates, and serves time-aware search (`--as-of`), CLI, a read-only FastAPI app, an MCP server, and portable exports (SQLite + FTS5, JSONL, GraphML, optional Parquet).

**Key technical features:**

- Time-aware search: `search(..., as_of=...)`, `status_as_of()`, amendment chains.
- MCP server with 5 read-only tools; Mangum handler for AWS Lambda (optional extra).
- No PDFs in git; only metadata, source URLs and extracted text.

**Tech stack:** Python 3.10–3.13, FastAPI, Typer CLI, uv, SQLite + FTS5, MCP, Mangum.

**Repo:** https://github.com/nurunnobejisan/niyom (no live demo)

**Status:** Version 0.5.0 · not yet published or hosted; public release pending maintainer approval (issue #11); annotations license pending ([LICENSE-DATA](https://github.com/nurunnobejisan/niyom/blob/main/LICENSE-DATA)).

### 4. [lambda-afterwork](https://github.com/nurunnobejisan/lambda-afterwork) — Deferred work after an AWS Lambda response

**Problem:** work deferred after an AWS Lambda response is silently frozen or lost.

**How it works:** `after_response` defers work until after the Lambda handler returns; FastAPI/Mangum adapter wraps the app so deferred work drains post-response; an AST/flake8 checker (AW001–AW004) flags patterns that silently drop deferred work.

**Key technical features:**

- `defer()` + `after_response` decorator; post-response drain semantics.
- FastAPI/Mangum adapter; local fake measurements (e.g. `create_task` fire-and-forget: 10/10 lost locally).
- Local evidence only; AWS benchmark not yet run.

**Tech stack:** Python, FastAPI, Mangum, flake8.

**Repo:** https://github.com/nurunnobejisan/lambda-afterwork (no live demo)

**Status:** v0.1.0 tag; source-only (not yet on PyPI); AWS benchmark not yet run.

---

## Additional projects

| Project | What it does | Tech stack | Links |
| --- | --- | --- | --- |
| [MetaCraft Studio](https://github.com/nurunnobejisan/metacraft-studio) | Section-aware meta title & description engine (local Ollama + deterministic fallback, zero hosted-LLM egress) | Next.js, React, TypeScript, Tailwind, zod | [Repo](https://github.com/nurunnobejisan/metacraft-studio) · [Live demo](https://metacraft-studio.vercel.app) |
| [Strategy List Automation](https://github.com/nurunnobejisan/strategy-list-automation) | Crawls a site, audits 166 directories in real time, exports a strategy list (Google Sheets/Excel) | Python, FastAPI, uvicorn | [Repo](https://github.com/nurunnobejisan/strategy-list-automation) · [Live demo](https://strategy-list-automation.vercel.app) |
| [MapCitation Studio](https://github.com/nurunnobejisan/MapCitation-Studio) | Generates up to 20,000 My Maps citation pins as one KML upload plus CSV backups | Python, FastAPI, Leaflet | [Repo](https://github.com/nurunnobejisan/MapCitation-Studio) · [Live demo](https://mapcitation-studio.vercel.app) |
| [SEO Visibility Report](https://github.com/nurunnobejisan/seo-visibility-report) | Crawl + keyword workbooks → client-ready SEO visibility deck (PPTX) + JSON summary | Python, Flask, python-pptx, openpyxl | [Repo](https://github.com/nurunnobejisan/seo-visibility-report) · [Live demo](https://seo-vercel-rho.vercel.app) |
| [Banglish Normalizer](https://github.com/nurunnobejisan/banglish-normalizer) | Detect, transliterate and normalize Banglish (romanised Bengali) and Bangla text | Pure Python (zero runtime deps) | [Repo](https://github.com/nurunnobejisan/banglish-normalizer) |
| [SEO Studio WP](https://github.com/nurunnobejisan/seo-studio-wp) | WordPress companion for SEO Studio: `/llms.txt`, JSON-LD, AI crawler policy, Bangla slug preservation | PHP, WordPress | [Repo](https://github.com/nurunnobejisan/seo-studio-wp) |

---

## Technical expertise

### Search & SEO engineering

- Technical SEO audits with measured / estimated / unavailable provenance labels.
- Schema.org / JSON-LD generation and validation; GEO / AI-search readiness checks.
- SERP pixel budgeting (580px / 920px), `/llms.txt` generation, WordPress integration.

### AI & language systems

- Executable agent benchmarks scored on final DB / workspace state (BanglaTau).
- Local/offline LLM integration (Ollama) with deterministic fallbacks; zero hosted-LLM egress.
- Retrieval and knowledge graphs (SQLite + FTS5, MCP servers); Bangla/Banglish detection, transliteration and normalization.

### Web & product

- TypeScript, Next.js (App Router), React, Tailwind CSS; Python (FastAPI, Flask); Chrome Manifest V3; PHP / WordPress.

### Automation & quality

- Python (pytest, ruff, mypy), GitHub Actions, Vercel, Docker; reproducible exports and attestation bundles.

### Mobile

- Flutter / Dart (legacy demo and toolkit apps; no CI workflow).

---

## Selected open-source contributions

Maintained under the [`nurunnobejisan`](https://github.com/nurunnobejisan) account:

- [SEO-Studio](https://github.com/nurunnobejisan/SEO-Studio), [BanglaTau](https://github.com/nurunnobejisan/BanglaTau), [Niyom](https://github.com/nurunnobejisan/niyom), [lambda-afterwork](https://github.com/nurunnobejisan/lambda-afterwork), [metacraft-studio](https://github.com/nurunnobejisan/metacraft-studio), [strategy-list-automation](https://github.com/nurunnobejisan/strategy-list-automation), [MapCitation-Studio](https://github.com/nurunnobejisan/MapCitation-Studio), [seo-geo-visibility-studio](https://github.com/nurunnobejisan/seo-geo-visibility-studio), [seo-visibility-report](https://github.com/nurunnobejisan/seo-visibility-report), [banglish-normalizer](https://github.com/nurunnobejisan/banglish-normalizer), [seo-studio-wp](https://github.com/nurunnobejisan/seo-studio-wp), [schemacraft-ai](https://github.com/nurunnobejisan/schemacraft-ai), [repo-pulse-api](https://github.com/nurunnobejisan/repo-pulse-api), [rickshaw-biye](https://github.com/nurunnobejisan/rickshaw-biye).

Note: no third-party (outside this account) contributions were found in the audit.

---

## Engineering principles

- Label every number: `measured` / `estimated` / `unavailable`.
- Honest empty states: "not measured yet" is a valid, reported state.
- Fail-closed safety: SSRF guards, secret scanning, strict input validation.
- CI gates: typecheck, lint, tests on every push.
- Reproducible evidence: frozen manifests, SHA-256 attestation, source links.
- Docs with every project.

---

## Current focus

- BanglaTau launch-readiness: frozen 192-task `v1.0` core; human validation pending.
- SEO-Studio v5 hardening.
- Niyom CI stabilization (public release still gated on maintainer approval).
- Publishing `banglish-normalizer` and `lambda-afterwork` when explicitly approved.

---

## Collaboration interests

- Bangla / Banglish NLP datasets and evaluation.
- Executable agent benchmarks scored on final system state.
- Open SEO / GEO measurement standards.
- Flutter / Bangla localization.
- Code review and issue triage.

---

## Contact

- LinkedIn: [linkedin.com/in/nurunnobe](https://www.linkedin.com/in/nurunnobe/)
- X / Twitter: [@nurunnobejisan](https://twitter.com/nurunnobejisan)
- GitHub: [@nurunnobejisan](https://github.com/nurunnobejisan)
