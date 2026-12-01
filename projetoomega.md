# Projeto Ômega (Ω)

Sistema pessoal que integra **conhecimento, agentes, tarefas e automações**
num mundo com representação visual. Em vez de ferramentas separadas
(obsidian, calendário, casa inteligente, GitHub…), um único mundo:
salas, mapas, personagens, objetos, projetos, biblioteca.

> A interface visual é a representação humana do sistema. Por baixo existe uma
> infraestrutura muito mais séria. Você não precisa "abrir uma função" —
> você vai até ela.

**Nome canônico:** Projeto Ômega · **símbolo:** Ω

---

## Estado

| | |
| --- | --- |
| Fase | Definição do sistema (escopo + glossário) |
| Documentação | `escopo-parte1.md` … `escopo-parte6.md` |
| Plano de ação | [`docs/plano-acao.md`](docs/plano-acao.md) — **memória de retomada** |
| Skills | 38 engineering skills (`skills/`) |
| Visibilidade | Privado · sem licença |

## Retomar em outra máquina

```sh
git clone https://github.com/CaimDeLaMancha/OMEGA.git
cd OMEGA
sh scripts/bootstrap.sh     # liga as proteções do git
git pull
```

Depois leia, nesta ordem:

1. [`docs/plano-acao.md`](docs/plano-acao.md) — de onde parou
2. [`GLOSSARY.md`](GLOSSARY.md) — termos já resolvidos
3. `docs/adr/` — decisões irreversíveis (se houver)

Não releia o escopo inteiro: o plano já aponta a parte relevante de cada
`escopo-parteN.md`.

## Organização

```
OMEGA/
├── AGENTS.md                  # instruções gerais e convenções
├── GLOSSARY.md                # termos do domínio
├── README.md
├── CONTRIBUTING.md            # fluxo Git Flow, commits, PRs
├── SECURITY.md                # credenciais, escopos de token, proteções
├── CHANGELOG.md               # histórico de versões (SemVer)
├── escopo-parte{1..6}.md      # visão, roadmap, conceitos, MVP, equipe
├── skills-wiki-portugues.md    # wiki das skills em português
├── docs/
│   ├── plano-acao.md          # memória de retomada
│   ├── adr/                   # Architecture Decision Records
│   └── agents/                # config das skills
│       ├── issue-tracker.md   #   GitHub Issues via gh
│       ├── triage-labels.md   #   vocabulário de 15+6 labels
│       └── domain.md          #   GLOSSARY + ADRs
├── skills/                    # 38 skills (SKILL.md)
├── .opencode/commands/        # wrapper /comando de cada skill
├── .githooks/                 # hooks de proteção (versionados)
├── scripts/bootstrap.sh       # liga os hooks após clone
└── .github/
    ├── workflows/             # ci.yml + guard-master.yml
    ├── ISSUE_TEMPLATE/        # bug, feature, decision
    ├── PULL_REQUEST_TEMPLATE.md
    └── CODEOWNERS
```

## Branches

```
feature/*  ──PR──►  develop  ──PR──►  master
```

`master`, `main` e `develop` **não aceitam push direto**:

- **Local:** `.githooks/pre-push` recusa o push antes que ele aconteça
- **Server-side:** `guard-master.yml` reverte push direto e abre issue

Funciona em qualquer máquina **após** `sh scripts/bootstrap.sh`. Sem esse
passo, o guard server-side ainda cobre — é a rede de segurança.

## Skills

38 skills de engenharia. Invocação:

| Forma | Exemplo |
| --- | --- |
| Comando | `/grill-with-docs`, `/to-spec`, `/tdd`, `/code-review` |
| Menção | `@skill-id` direto no prompt |
| Router | `/ask-alpha` — pergunta qual skill usar |

Principais fluxos:

- **Ideia → deploy:** `/grill-with-docs` → `/to-spec` → `/to-tickets` → `/implement` → `/tdd` → `/code-review` → `/pr`
- **Diagnóstico:** `/diagnosing-bugs`
- **Planejamento longo:** `/wayfinder` (mapa + tickets)
- **Documentação:** `/domain-modeling` (glossário e ADRs)

Setup entre projetos: `/setup-alpha-skills`.

## Issue tracker

GitHub Issues via `gh`. Convenções em
[`docs/agents/issue-tracker.md`](docs/agents/issue-tracker.md),
labels em [`docs/agents/triage-labels.md`](docs/agents/triage-labels.md).

> **Plano free:** *native issue dependencies* indisponível (`404`).
> Fallback: `Blocked by: #12` no topo do corpo da issue.

## Licença

**Nenhuma.** Repositório pessoal e privado — sem permissão de uso, cópia ou
distribuição. Se um dia for público, a licença será escolhida então.