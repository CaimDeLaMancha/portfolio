# Portfólio Pessoal e Profissional — Caio Miguel Dias Pereira

[![GitHub Pages](https://img.shields.io/badge/GitHub%20Pages-Online-brightgreen)](https://caimdelamancha.github.io/portfolio/)
[![GitHub Repo](https://img.shields.io/badge/GitHub-Repository-blue)](https://github.com/CaimDeLaMancha/portfolio)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![HTML](https://img.shields.io/badge/HTML-5-E34F26?logo=html5&logoColor=white)](https://validator.w3.org/)
[![CSS](https://img.shields.io/badge/CSS-3-1572B6?logo=css3&logoColor=white)](https://jigsaw.w3.org/css-validator/)

## 🌐 Site Público

**URL:** https://caimdelamancha.github.io/portfolio/

Um portfólio pessoal e profissional responsivo, desenvolvido do zero com HTML5, CSS3 e JavaScript puro (sem frameworks), seguindo todas as exigências do curso Técnico em Informática (INF04N).

## 📋 Sobre o Projeto

O site reúne, em uma página única, as seguintes áreas:

- **Perfil:** Apresentação pessoal, formação e interesses de estudo
- **Competências:** Cards organizados com CSS Grid, tabela de horários de disponibilidade e experiência como jovem aprendiz
- **Projetos:** Portfólio próprio (HTML5/CSS3/JS), sistema de controle de estoque em Python, FlowMind (SaaS de gestão de chamados), Automação de Remessas (processos com GED Claro), Estoque TI (controle patrimonial), Projeto Ômega (orquestração de IA) e Bomm Paladar (site de cardápio digital para restaurante)
- **Trajetória:** Linha do tempo de formação e prática profissional
- **Contato:** Formulário com validação em JavaScript

### 🛠 Tecnologias Utilizadas

| Tecnologia | Finalidade |
|------------|------------|
| **HTML5** | Estrutura semântica da página |
| **CSS3** | Estilização, layout responsivo e variáveis CSS |
| **JavaScript Puro** | Validação de formulário, interatividade e dinamismo |
| **GitHub Pages** | Hospedagem gratuita do site publicado |
| **W3C Validator** | Validação de HTML e CSS |

### ✅ Características Principais

- ✅ **Estrutura semântica** com `header`, `nav`, `main`, `section`, `article`, `figure` e `footer`
- ✅ **Hierarquia de títulos** com `h1`, `h2` e `h3`
- ✅ **Listas ordenadas** (`ol`) e **não ordenadas** (`ul`)
- ✅ **Tabela** com `caption`, `thead`, `tbody` e `scope`
- ✅ **Imagens** com texto alternativo (`alt`) e favicon
- ✅ **Formulário de contato** com validação em JavaScript (`preventDefault`, `trim`, mensagens de erro e sucesso, `reset`)
- ✅ **Layout** com Flexbox e CSS Grid, variáveis CSS, reset global e media query para telas de até 768px
- ✅ **Acessibilidade:** link "pular para o conteúdo", foco visível, `aria-labelledby`, `aria-live`, `role="status"` e menu com `aria-expanded`
- ✅ **HTML validado** no W3C Markup Validator: **0 erros e 0 avisos**
- ✅ **CSS validado** no W3C CSS Validator: **0 erros** (38 avisos sobre variáveis CSS são inerentes ao uso exigido na atividade)
- ✅ **Responsividade** testada em 1440px, 1024px, 768px e 390px — sem rolagem horizontal indesejada
- ✅ **Movimento reduzido** respeitado via `prefers-reduced-motion`
- ✅ **Formulário** que não recarrega a página e fornece feedback visual imediato

## 📸prints do Projeto

<img src="comprovacoes/04-site-desktop.png" alt="Site em tela cheia (1440px)" width="400"/>
<img src="comprovacoes/05-site-mobile.png" alt="Site em modo celular (390px)" width="200"/>
<img src="comprovacoes/06-formulario-sucesso.png" alt="Mensagem de sucesso do formulário" width="300"/>

## 📁 Estrutura de Arquivos

```text
projeto-web-01/
├── index.html          # Página principal (HTML semântico)
├── README.md           # Esta página (documentação do projeto)
├── assets/
│   ├── favicon.svg     # Ícone do site
│   └── foto-perfil.jpg # Foto de perfil do autor
├── css/
│   └── style.css       # Estilos com variáveis CSS e layout responsivo
└── js/
    └── script.js       # Lógica JavaScript (validação, menu, destaque de seção)
```

## 🚀 Como Executar Localmente

1. Abra a pasta `projeto-web-01` no Visual Studio Code.
2. Abra o `index.html` com o **Live Server**, ou execute um servidor local:

```bash
python -m http.server 5500
```

3. Acesse `http://localhost:5500/`.

> **Não há dependências, instalação ou etapa de build.** O site é 100% estático.

## 📜 Licença

Este projeto está licenciado sob a **MIT License** - veja o arquivo [LICENSE](LICENSE) para detalhes.

## 👨‍💻 Autor

**Caio Miguel Dias Pereira**

- **GitHub:** [@CaimDeLaMancha](https://github.com/CaimDeLaMancha)
- **Localização:** Montes Claros, Minas Gerais, Brasil
- **Curso:** Técnico em Informática — INF04N

E-mail: caiom.dias31@gmail.com

---

> **Projeto acadêmico desenvolvido para a disciplina de Linguagem de Programação para Web.**  
> Orientador: Emiliano  
> Entrega prevista: 30/11/2026