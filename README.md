# Workshop Example — Service Maturity

Dummy **rewards catalog** service used to demo the **Service Maturity** scorecard.

This repo is intentionally **Gold** on Service Maturity so attendees can change one rule and see the agentic fix workflow fire.

## Scorecard mapping

| Level | Rule | Evidence in this repo |
|-------|------|------------------------|
| Bronze | `require_readme` | `README.md` (this file) |
| Silver | `require_service_tier` | `.port/service-metadata.json` → `tier-2` |
| Gold | `require_team_ownership` | `.port/service-metadata.json` → `owning_team` |

## Setup

This catalog service indexes reward SKUs for LineX travel markets.

```bash
python3 src/main.py
```

## Ownership

- **Team:** platform-engineering
- **Tier:** tier-2
- **Slack:** #rewards-catalog

## Suggested workshop degrade

```bash
rm README.md
# Then patch Port entity has_readme=false
```

Or trigger a dry-run from Actions → **Port Agentic Scorecard Fixer** → `require_readme`.

## Port entity

`example-maturity-service` — set `repository_url` to this repo after publish.
