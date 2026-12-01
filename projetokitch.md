# KITCH

Plataforma B2B de gestão de cardápios digitais interativos: QR Code na mesa, pedidos em tempo real, preços dinâmicos (Dynamic Pricing & Menu Engine) e painel de cozinha (KDS).

> O projeto ainda está em fase de configuração de base. Este guia leva um novo dev do clone até o ambiente pronto para programar.
>
> - **Pessoas que não programam**: siga o [guia para não técnicos](docs/guia-nao-tecnico.md).
> - **Erros de instalação**: veja o [troubleshooting](docs/troubleshooting.md).

## Pré-requisitos

Instale antes de continuar:

- [Git](https://git-scm.com/)
- [Node.js](https://nodejs.org/) (LTS)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) — usado depois para Postgres/Redis
- [Visual Studio Code](https://code.visualstudio.com/)
- [GitHub CLI (`gh`)](https://cli.github.com/) — usado para issues, PRs e autenticação

Confirme as versões:

```bash
git --version
node --version
docker --version
code --version
gh --version
```

Docker precisa estar **em execução**, não apenas instalado. Depois de abrir o Docker Desktop, confirme:

```bash
docker info
```

Um erro de conexão no `docker info` indica que o Docker não está rodando.

## 1. Clonar o projeto

```bash
git clone https://github.com/CaimDeLaMancha/KITCHO.git
cd KITCHO
git fetch origin
git checkout develop
```

As branches seguem Git Flow:

- `master` — produção
- `develop` — integração (base de trabalho do dia a dia)
- `feature/<modulo>/<nome>` — funcionalidades

## 2. Autenticação no GitHub

Login no `gh` (abre o navegador; use a conta `CaimDeLaMancha` ou peça acesso ao dono do repositório):

```bash
gh auth login
```

Configure seu nome e e-mail (usado nos commits):

```bash
git config --global user.name "Seu Nome"
git config --global user.email "seu@email.com"
```

O Git for Windows já instala o gerenciador de credenciais; o primeiro push pede o login uma única vez.

## 3. Skills dos agentes de IA

As skills do projeto vêm do repositório [mattpocock/skills](https://github.com/mattpocock/skills) e são instaladas localmente (não versionadas no git). Siga o [tutorial de instalação](docs/tutorial-skills.md) para **Claude Code** ou **opencode**.

## 4. Instalar as extensões do VSCode

Abra a pasta do projeto no VSCode:

```bash
code KITCHO
```

Na aba **Extensões** (Ctrl+Shift+X), filtre por `@recommended` e instale todas as listadas. Alternativa por terminal:

```bash
code --install-extension esbenp.prettier-vscode
code --install-extension dbaeumer.vscode-eslint
code --install-extension EditorConfig.EditorConfig
code --install-extension ms-azuretools.vscode-docker
code --install-extension eamodio.gitlens
code --install-extension github.vscode-pull-request-github
code --install-extension eamodeo.git-graph
code --install-extension ckolkman.vscode-postgres
code --install-extension cweijan.vscode-redis-client
code --install-extension ms-vsliveshare.vsliveshare
```

As demais (`extensions.json`) são recomendadas e opcionais; o VSCode as sugere na aba Recomendadas assim que o projeto é aberto. Formatação (Prettier, EditorConfig), lint e autofetch já vêm configurados por `.vscode/settings.json` e `.editorconfig`.

### Alternativa: Zed

O projeto também suporta o [Zed](https://zed.dev). Abra o diretório no Zed e ele instala automaticamente as extensões equivalentes às do VSCode, configuradas em `.zed/settings.json`:

| VSCode | Zed | Detalhe |
| ------ | --- | ------- |
| EditorConfig | `editorconfig` | Auto-instalada |
| Docker + Compose | `dockerfile`, `docker-compose` | Suporte/LSP dos arquivos |
| Postgres (ckolkman) | `postgres-language-server` | LSP SQL |
| Color Highlight | `color-highlight` | Auto-instalada |
| Bracket Pair Color | `colorizer` | Parênteses coloridos |
| Dracula Theme | `dracula` | Tema |
| markdownlint | `markdownlint` | LSP Markdown |
| Material Icon | `material-icon-theme` | Ícones de arquivo |

O que o Zed já traz nativo (sem extensão): Prettier (formatter padrão de JS/TS), ESLint (LSP com `source.fixAll.eslint` no save), suporte a `.editorconfig`, indent guides, colaboração e blame inline. Não há equivalente real para Git Graph, GitHub PR, cliente Redis, color picker, color-the-tag-name e Polacode.

## 5. Ambiente do projeto

- `AGENTS.md` / `CLAUDE.md` — instruções para as IAs (opencode / Claude Code). Mantenha os dois idênticos.
- `CONTEXT.md` — glossário do domínio e vocabulário do projeto.
- `docs/` — guia de onboarding, tutorial de skills, catálogo de labels, troubleshooting, issue tracker (GitHub via `gh`), labels de triagem e layout de documentação de domínio.
- `README.md` — este guia.
- `skills-lock.json` — versão das skills de IA instaladas.

O código da aplicação será adicionado quando a stack for definida (ver próximos passos em issues).

## 6. Fluxo de trabalho

1. Atualize `develop`: `git pull origin develop`
2. Crie branch a partir de `develop`: `git checkout -b feature/<modulo>/<nome> develop`
3. Faça commits atômicos seguindo Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`…)
4. Envie: `git push origin feature/<modulo>/<nome>`
5. Abra um **Pull Request** para `develop` (use `gh pr create` ou a extensão GitHub PR)

Regras gerais:

- Mensagens de commit em pt-BR, concisas, descrevendo o efeito da mudança.
- Não faça push direto para `master` ou `develop`.
- Depois do envio, pré-filtre para revisão (TDD, lint, typecheck conforme disponível no módulo).

## 7. Status da base

Pronto nesta fase:

- [x] Reestruturar contexto base (rename) e instruções para IAs
- [x] Configurar repositório Git (origem, branch `develop`)
- [x] Definir ambiente VSCode (extensões, formatação, lint)
- [x] Documentar domínio (`CONTEXT.md`)
- [x] Tutorial de instalação das skills (`docs/tutorial-skills.md`)
- [x] Guia de onboarding para não técnicos (`docs/guia-nao-tecnico.md`)
- [x] Troubleshooting de instalação (`docs/troubleshooting.md`)
- [x] Templates de issue/PR e labels de triagem (`.github/`)
- [x] Catálogo de labels com sincronização automática (`docs/labels.md`)
- [ ] Definir stack do projeto
- [ ] Provisionar Postgres/Redis (Docker Compose)
- [ ] Documentar arquitetura da aplicação
-