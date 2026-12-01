# Automação de Remessas GED CLARO

Sistema para extração, higienização, auditoria analítica e estruturação de remessas da API GEDGE Claro. Persistência MySQL-only (Docker/Portainer), modo incremental # KANG

Sistema operacional para salões, barbearias e profissionais de beleza: agenda, atendimento, caixa, pagamento, comissão e relatórios no mesmo lugar. Multi-tenant, com o dado de cada Organização isolado por construção.

> Nome de produto provisório: **StudioFlow** (ver `VisãoGeral.md`).

## Status

**Beta.** Antes do 1.0, apenas quebras de contrato público sobem `minor` e exigem changeset (SemVer via changesets).

Já funciona de ponta a ponta:

- **Ciclo da agenda** — cadastro de Organização, Profissionais, Clientes e Serviços, expediente, Agendamento até o Atendimento imutável (primeira fatia: [`docs/tecnica/mvp-primeira-fatia.md`](docs/tecnica/mvp-primeira-fatia.md)).
- **Ciclo do dinheiro** — caixa diário (abrir, movimentar, fechar), pagamento com provedor manual, estorno com motivo, comissão em três modos e relatórios de faturamento, ticket médio, comissão por Profissional e pendências, com exportação CSV.
- **Perfis e Permissões** — matriz visual por módulo, editável, com efeito imediato na próxima requisição, sem novo login.
- **Jobs** — worker próprio com fila no Postgres e idempotência; No-show automático já roda sozinho.
- **Fila de espera** — entrada sem login com preferência de data/horário, posição por ordem de chegada, saída a qualquer momento e tela do gestor (`/fila-de-espera`). Oferta automática de vaga e expiração seguem em construção (ticket 17).

O restante do MVP — agendamento público, oferta/validade da fila de espera, conta do Cliente, notificações, LGPD, PWA e operação de campo, segurança e observabilidade — está em construção por tickets: ver [issues](../../issues) e [`docs/spec-mvp-restante.md`](docs/spec-mvp-restante.md).

## Módulos

| Módulo | O que resolve |
|---|---|
| Agenda | expediente, disponibilidade e Agendamento com máquina de estados |
| Atendimento | conclusão imutável, receita e comissão gravadas, estorno rastreável |
| Caixa | sessão por dia, entradas, saídas e fechamento que bate por construção |
| Pagamentos | pendência, baixa manual e provedor de pagamento trocável |
| Comissão | percentual por Serviço, percentual por Profissional ou sem comissão |
| Relatórios | faturamento, volume, ticket médio, comissão e pendências (JSON e CSV) |
| Perfis e Permissões | matriz por módulo × ação, vigência imediata |
| Catálogo | Clientes, Serviços, Profissionais e recursos |
| Fila de espera | entrada sem login, posição por chegada, saída e painel do gestor |

## Stack

| Camada | Tecnologia |
|---|---|
| Front | Next.js 15 (App Router), TypeScript |
| API | NestJS, TypeScript |
| Banco | PostgreSQL 16 |
| Domínio | `@kang/domain` — pacote compartilhado, sem dependência de infra |
| Monorepo | pnpm workspaces |
| Jobs | worker próprio, fila persistida no Postgres (sem peça de infra nova) |
| E2E | Selenium WebDriver |

## Estrutura

```
apps/
├── web/        Next.js — interface do gestor
├── api/        NestJS — HTTP, jobs, migrações
└── e2e/        suíte de navegador (Selenium)
packages/
└── domain/     regras de negócio puras: máquina de estados, schemas, permissões
docs/
├── requisitos/ ~130 regras por módulo, com critérios de aceite
├── adr/        Architecture Decision Records
├── tecnica/    implantação, primeira fatia, API
└── agents/     convenções usadas pelos agentes de código
CONTEXT.md      glossário do domínio — fonte de verdade dos termos
```

## Início rápido

Pré-requisitos: Node 20+, Docker, pnpm 9.

```bash
pnpm install
pnpm --filter @kang/domain build     # compila o pacote de domínio (tipos da API)
cp apps/api/.env.example apps/api/.env
cp apps/web/.env.example apps/web/.env
docker compose up -d                 # Postgres 16
pnpm db:migrate
pnpm db:seed                         # dados de demonstração (opcional)

pnpm dev:api                         # terminal 1 — http://localhost:3001/api
pnpm dev:web                         # terminal 2 — http://localhost:3000
pnpm --filter @kang/api start:worker # terminal 3 — worker de jobs
```

O worker é processo separado: com ele parado a API funciona normalmente, mas os jobs (como o No-show automático) não rodam — a fila vive no Postgres e retoma quando ele volta.

Guia completo com comandos úteis e troubleshooting: [`docs/tecnica/implantacao.md`](docs/tecnica/implantacao.md).

## Testes

| Comando | O que cobre |
|---|---|
| `pnpm test` | unidades de domínio, web e API |
| `pnpm test:integration` | API contra Postgres real (requer `docker compose up -d`) |
| `pnpm test:e2e` | fluxos de tela (requer app de pé + Chrome local) |
| `pnpm typecheck` | tipos em todos os pacotes |

## Documentação

| Documento | Conteúdo |
|---|---|
| [`CONTEXT.md`](CONTEXT.md) | glossário canônico — termos obrigatórios, sinônimos evitados |
| [`docs/README.md`](docs/README.md) | índice da documentação e regras de escrita |
| [`docs/spec-mvp.md`](docs/spec-mvp.md) | spec da primeira fatia: problema, decisões de implementação e de teste |
| [`docs/spec-mvp-restante.md`](docs/spec-mvp-restante.md) | escopo restante até o MVP completo |
| [`docs/requisitos/`](docs/requisitos/) | requisitos por módulo |
| [`docs/adr/`](docs/adr/) | decisões estruturais registradas |
| [`docs/tecnica/`](docs/tecnica/) | implantação e decisões técnicas |
| [`VisãoGeral.md`](VisãoGeral.md) | visão de produto e roadmap |

## Convenções

- **Idioma:** português (Brasil) em código, comentários, commits e documentação.
- **Glossário:** os termos do `CONTEXT.md` são obrigatórios; sinônimos listados ali são evitados.
- **Tenancy:** filtro por `organizationId` em toda query de domínio (ADR-0001).
- **Atendimento é imutável:** correção apenas por estorno rastreável (ADR-0002).
- **Versionamento:** changesets em `.changeset/`; beta usa `minor` para mudança de contrato público.
- **Agente de código:** as instruções estão em [`AGENTS.md`](AGENTS.md).
 checkpoint, download paralelo e exportação de Excel sob demanda.

## Funcionalidades

- **API GEDGE**: credenciais via `.env`, criptografia AES (CBC/PKCS7), sessões HTTP isoladas por thread, auto-relogin em `401/403`.
- **Modo incremental**: checkpoint da remessa mais recente no MySQL; com `DATA_INICIO` vazio, busca só o que falta.
- **Pipeline vetorizado**: download paralelo multi-worker, sanitização em Pandas (nulos, `.0`, zeros à esquerda), idempotência pelo state no banco.
- **MySQL-only**: 7 tabelas (`execucoes`, `checkpoint`, `revendas`, `lotes`, `remessas`, `linhas`, `erros`) via SQLAlchemy + Alembic. Nenhum Excel gerado automaticamente.
- **Exportação on-demand**: planilhas com abas `DADOS`/`AUDITORIA` via `scripts/exportar.py`, com mesclagem acumulativa por lote.
- **Dashboard Excel**: template conectado ao MySQL via ODBC.

## Instalação

```powershell
python -m venv .venv
.\.venv\Scripts\activate
pip install -r tests_data/requirements.txt
pip install -r tests_data/requirements-dev.txt
```

1. Suba o MySQL 5.7 com `config/docker-compose.yml` (banco `automacao_remessas`).
2. Copie `config/.env.example` para `.env` na raiz e preencha API, chaves AES e MySQL.

## Uso

```powershell
python main.py              # execução completa
python -m pytest            # testes (137 passed, 25 skipped)
python scripts/exportar.py  # exporta Excel sob demanda
```

## Estrutura

```
main.py                     Entry point
src/                        config, API GEDGE, processamento, state, logs
src/orchestrator/           Lógica central (executar_rodada)
src/db/                     SQLAlchemy + migrações Alembic
scripts/                    exportar, dashboard, limpeza, backup/restore MySQL
config/                     docker-compose.yml e .env.example
tests/                      Suíte pytest
docs/                       Mapa de documentação completa
CONTEXT.md                  Glossário de domínio
```

## Documentação

| Doc | Para que serve |
|---|---|
| [docs/README.md](docs/README.md) | Mapa completo da documentação |
| [docs/HOW_TO_RUN.md](docs/HOW_TO_RUN.md) | Pré-requisitos, execução, testes, migrações |
| [docs/REFERENCIA_DE_MODULOS.md](docs/REFERENCIA_DE_MODULOS.md) | Catálogo de módulos/classes/funções |
| [docs/REFERENCIA_DE_SCRIPTS.md](docs/REFERENCIA_DE_SCRIPTS.md) | CLI dos scripts |
| [docs/ODBC_SETUP.md](docs/ODBC_SETUP.md) | Dashboard Excel ↔ MySQL via ODBC |
| [docs/ERROS.md](docs/ERROS.md) | Catálogo de erros e ações |
| [docs/adr/](docs/adr/) | Decisões de arquitetura |