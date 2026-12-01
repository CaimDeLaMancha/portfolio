# Portfólio Pessoal e Profissional — Caio Miguel

Site de portfólio desenvolvido com **HTML5, CSS3 e JavaScript puro**, sem frameworks, como parte das atividades práticas do curso Técnico em Informática (turma INF04N).

## Site publicado

- **Portfólio:** <https://caimdelamancha.github.io/meu-portfolio/>
- **Repositório:** <https://github.com/CaimDeLaMancha/meu-portfolio>

## Sobre o projeto

O site reúne, em uma página única e responsiva:

- **Perfil:** apresentação, interesses e o que estou estudando no momento.
- **Competências:** cards com habilidades, tabela de ferramentas e experiência como jovem aprendiz.
- **Projetos:** portfólio publicado e diversos projetos pessoais/acadêmicos.
- **Trajetória:** linha do tempo de formação e prática profissional.
- **Formulário de contato** com validação e mensagem de retorno em JavaScript.

## Identidade visual

- Tema editorial dark: fundo `#0a0a0a`, superfícies `#101010` e acento em laranja queimado `#d24a1c`.
- Tipografia: **Big Shoulders Display** (títulos), **Instrument Sans** (texto) e **IBM Plex Mono** (rótulos e dados).
- Linhas finas (hairline), numeração de seções, tabela e cards com bordas discretas, sem gradientes ou efeitos decorativos.
- Menu compacto com botão de abertura em telas de até 768px, versão empilhada exigida no roteiro.
- Movimento reduzido respeitado via `prefers-reduced-motion`.

## Estrutura de arquivos

```text
projeto-web-01/
├── index.html
├── README.md
├── assets/
│   ├── favicon.svg
│   └── foto-perfil.jpg
├── css/
│   └── style.css
└── js/
    └── script.js
```

> **Foto de perfil:** o arquivo `assets/foto-perfil.jpg` é um monograma provisório com as iniciais CM. Substitua-o por uma foto real, mantendo o mesmo nome e caminho, para que a imagem apareça automaticamente no site.

## Como executar

1. Abra a pasta `projeto-web-01` no Visual Studio Code.
2. Abra o `index.html` com o **Live Server**, ou execute um servidor local:

   ```bash
   python -m http.server 5500
   ```

3. Acesse `http://localhost:5500/`.

Não há dependências, instalação ou etapa de build. O site é 100% estático.

## Requisitos atendidos

- Estrutura semântica: `header`, `nav`, `main`, `section`, `article`, `figure` e `footer`.
- Hierarquia de títulos com `h1`, `h2` e `h3`.
- Listas ordenadas (`ol`) e não ordenadas (`ul`).
- Tabela com `caption`, `thead`, `tbody` e `scope`.
- Imagens com texto alternativo e favicon.
- Formulário de contato com validação em JavaScript (`preventDefault`, `trim`, mensagens de erro e sucesso, `reset`).
- Layout com Flexbox e CSS Grid, variáveis CSS, reset global e media query para telas de até 768px.
- Acessibilidade: link "pular para o conteúdo", foco visível, `aria-labelledby`, `aria-live`, `role="status"` e menu com `aria-expanded`.
- HTML validado no W3C Markup Validator sem erros ou avisos.
- CSS validado no W3C CSS Validator sem erros. Restam 38 alertas informativos do próprio validador sobre variáveis CSS ("not statically checked"), inerentes ao uso de variáveis exigido na atividade.

## Validação

- HTML: <https://validator.w3.org/>
- CSS: <https://jigsaw.w3.org/css-validator/>

## Autor

**Caio Miguel Dias Pereira** — Montes Claros/MG
GitHub: <https://github.com/CaimDeLaMancha>

---

## Projetos Adicionais — Repositório GitHub

Além do portfolio presente neste repositório, mantenho os seguintes projetos pessoais e acadêmicos no GitHub:

### 1. Projeto Ω – Ômega
- **Categoria:** Projeto pessoal de orquestração de IA
- **Status:** Planejamento e desenvolvimento progressivo
- **Descrição:** Sistema personalizado de organização, automação e orquestração de inteligências artificiais. Arquitetura central capaz de coordenar diferentes agentes de IA, distribuir tarefas conforme suas especialidades, integrar ferramentas e organizar informações em uma estrutura de conhecimento persistente.
- **Tecnologias:** OpenCode, OpenRouter, modelos de linguagem, Git, agentes de IA, automação, APIs, MCP, LSP e ferramentas de desenvolvimento assistido.
- **Link:** <https://github.com/CaimDeLaMancha/projeto-omega>

### 2. FlowMind
- **Categoria:** SaaS de gestão integrada de chamados
- **Status:** Planejamento e estruturação do MVP
- **Descrição:** Plataforma proposta de gestão integrada de chamados e solicitações empresariais. Arquitetura multiempresa com controle de permissões, SLAs, dashboards e API.
- **Funcionalidades do MVP:** Autenticação de usuários, gestão de empresas e usuários, organização de setores, categorias e subcategorias, controle de prioridades, definição de SLAs, atribuição de chamados, comentários e anexos, histórico de alterações, dashboards e API.
- **Conceitos técnicos:** Desenvolvimento SaaS, arquitetura multiempresa, controle de acesso, gestão de permissões, modelagem de dados, APIs, gestão de processos, planejamento de software, documentação técnica.
- **Link:** <https://github.com/CaimDeLaMancha/flowmind>

### 3. Estoque TI
- **Categoria:** Gestão patrimonial web
- **Status:** MVP e experimentação
- **Descrição:** Aplicação web voltada à organização de equipamentos e ativos de TI, com foco em controle patrimonial, consulta de informações e acompanhamento do estado dos equipamentos.
- **Funcionalidades:** Cadastro de equipamentos, consulta de patrimônio, edição e exclusão de registros, pesquisa e filtros, exportação de dados, histórico e auditoria, organização por filial, controle de estados dos equipamentos, controle de sessão e segurança básica.
- **Tecnologias:** Desenvolvimento web, operações CRUD, Playwright, testes automatizados, modelagem de informações, gestão de patrimônio, organização de requisitos.
- **Link:** <https://github.com/CaimDeLaMancha/estoque-ti>

### 4. Automação de Remessas
- **Categoria:** Automação de processos administrativos
- **Status:** Desenvolvimento e aprimoramento
- **Descrição:** Automação em Python para processamento de remessas e organização de informações. Integração com APIs, manipulação de arquivos Excel com OpenPyXL, criptografia de configurações, ambientes virtuais Python.
- **Atividades:** Organização de dados, integração com serviços externos, processamento de informações, manipulação de planilhas, geração de arquivos de saída, organização de configurações, automação de etapas operacionais.
- **Tecnologias:** Python, APIs, OpenPyXL, planilhas Excel, variáveis de ambiente (".env"), criptografia aplicada ao armazenamento de configurações, ambientes virtuais Python.
- **Link:** <https://github.com/CaimDeLaMancha/automacao-remessas>

### 5. BANDO
- **Categoria:** Aplicativo conceitual de organização e gamificação familiar
- **Status:** Concepção e estruturação
- **Descrição:** Proposta de aplicativo que busca aproximar famílias por meio de organização, atividades, responsabilidades e elementos de gamificação. Combina tarefas cotidianas, atividades educativas e mecanismos de progressão, criando uma experiência interativa para incentivar a participação de crianças e responsáveis na rotina familiar.
- **Funcionalidades propostas:** Sistema de missões e tarefas familiares, organização de atividades e responsabilidades, recompensas e progressão, personagens personalizáveis, ambientes virtuais, atividades educativas, organização de eventos e compromissos, integração entre rotina real e elementos de jogo.
- **Áreas envolvidas:** Concepção de produto, planejamento de funcionalidades, experiência do usuário, gamificação, organização de informações, pesquisa e desenvolvimento de ideias.
- **Link:** <https://github.com/CaimDeLaMancha/bando>

## Roadmap de Desenvolvimento

### Curto Prazo (1-3 meses)
- [ ] Adicionar 2-3 novos projetos ao portfólio
- [ ] Melhorar READMEs com badges de validação e tecnologias
- [ ] Otimizar perfil do LinkedIn com headline estratégica
- [ ] Entrar em contato com 3-5 empresas para vagas de estágio/júnior

### Médio Prazo (3-6 meses)
- [ ] Projeto público com README estratégico no GitHub
- [ ] Participação em hackathon ou desafio de código
- [ ] Expandir portfolio com projetos full-stack
- [ ] Especialização em uma área (Front-end, Python/IA, ou Infraestrutura)

### Longo Prazo (6-12 meses)
- [ ] Transição para posição full-time ou estágio remunerado
- [ ] Contribuição em projetos open-source
- [ ] Especialização técnica avançada
- [ ] Mentoria ou participação em comunidades de tecnologia

## Integração Rápida

🌐 **Portfólio:** https://caimdelamancha.github.io/meu-portfolio/
📦 **GitHub Principal:** https://github.com/CaimDeLaMancha/portfolio
🤖 **Outros Repositórios:** Vários projetos em desenvolvimento
💼 **LinkedIn:** Disponível para conexão (Montes Claros/MG | Remoto/Híbrido)
📄 **Comprovações:** https://github.com/CaimDeLaMancha/portfolio/tree/main/comprovacoes

---

Projeto acadêmico desenvolvido para a disciplina de Linguagem de Programação para Web.