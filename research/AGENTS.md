# Repository Guidelines

## Project Structure & Module Organization

This directory holds DeepRealm research on industry intelligence and chemistry feasibility.

- `assets/`: audits of existing repositories, products, strategy, and operations, plus `quality_report_reconstructed.json`.
- `industry/`: sector, supplier, manufacturing, laboratory, and regulatory dossiers, plus the target-account database (`target-accounts*.csv`, `target-accounts.xlsx`) and its source records and tools in `industry/account-db/`.
- `capability/`: analyses of compute costs, method accuracy, resources, and feasibility.
- `synthesis/`: numbered documents covering gaps, industry operations, pipeline architecture, strategic positioning, the stated vision and stack, and the account map.

Place supporting research in the relevant dossier directory and consolidated conclusions in `synthesis/`. The pipeline described in `synthesis/02-pipeline-architecture.md` is a build proposal; its source tree and Make targets are not present here.

## Build, Test, and Development Commands

There is no application build, local server, or package manifest in this directory. Run these inspection commands from this directory:

- `rg --files assets industry capability synthesis`: list research files.
- `rg -n 'UNVERIFIED|derived|Sources' assets industry capability synthesis`: locate evidence labels and source sections.
- `python3 -m json.tool assets/quality_report_reconstructed.json > /dev/null`: validate the report's JSON syntax.
- `python3 -I industry/account-db/tools/validate_record.py industry/account-db/final/*.json`: validate the account records (every fact needs a source URL, a verbatim quote and an as-of). `industry/target-accounts.md` section 7 explains how to rebuild the tables.

Commands quoted inside dossiers may belong to other repositories; check their stated working directory before running them.

## Writing Style & Naming Conventions

Use descriptive, lowercase, hyphenated Markdown filenames, such as `gpu-economics.md`. Preserve the numbered synthesis sequence (`00-gaps.md` through `05-account-map.md`). Use one top-level heading, hierarchical section headings, short paragraphs, and tables for comparisons. Label fenced code blocks with their language. Use spaces for indentation and preserve the JSON report's two-space indentation. No formatter or lint configuration is present.

## Evidence & Testing Guidelines

No automated test framework or coverage threshold is configured here. Review rendered Markdown, links, table alignment, and numerical calculations before submitting changes.

Attach sources and as-of dates to factual claims. Record units, currencies, reporting periods, and dated exchange rates. Mark calculations as derived and unsupported figures as `[UNVERIFIED]`. For benchmarks, retain the command, hardware, and measurement context. Reconcile affected synthesis conclusions and gap notes when dossier evidence changes.

## Commit & Pull Request Guidelines

Git history is unavailable in this checkout, so existing commit conventions cannot be verified. Prefer focused, imperative messages, such as `docs: clarify GPU cost assumptions`.

Keep each change focused on one research question. Pull requests should describe the conclusion changed, supporting sources, affected dossiers, and validation performed. Link relevant issues when available and disclose unresolved evidence gaps.
