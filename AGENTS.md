# Portfolio — agent instructions

Static personal/professional portfolio for the INF04N web-programming course.

- `projeto-web-01/` — the site itself (HTML5, CSS3, vanilla JavaScript). Publish target: GitHub Pages.
- `comprovacoes/` — evidence for the assignment: wireframe, validator output, screenshots, link checks.
- `plano_projeto_portfolio_prompt_mestre.md` — the master plan and hard requirements.
- `.agents/skills/` — installed engineering skills (`skills-lock.json` pins them).

## Agent skills

### Issue tracker

Issues and specs live as GitHub issues in `CaimDeLaMancha/portfolio`, managed with the `gh` CLI. See `docs/agents/issue-tracker.md`.

### Triage labels

The five canonical triage roles map 1:1 to labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.
