# Portfólio Pessoal e Profissional — Caio Miguel

Site de portfólio desenvolvido com **HTML5, CSS3 e JavaScript puro**, sem frameworks, como parte das atividades práticas do curso Técnico em Informática (turma INF04N).

## Site publicado

- **Repositório:** <https://github.com/CaimDeLaMancha/portfolio>
- **Site (GitHub Pages):** <https://caimdelamancha.github.io/portfolio/>

## Sobre o projeto

O site reúne, em uma página única e responsiva:

- **Perfil:** apresentação, interesses e o que estou estudando no momento.
- **Competências:** cards com habilidades, tabela de horários de disponibilidade e experiência como jovem aprendiz.
- **Projetos:** portfólio publicado e sistema de controle de estoque em Python.
- **Trajetória:** linha do tempo de formação e prática profissional.
- **Formulário de contato** com validação e mensagem de retorno em JavaScript.

## Identidade visual

- Tema escuro editorial: fundo `#0a0a0a`, superfícies `#101010` e um único acento em laranja queimado.
- Tipografia: **Big Shoulders Display** (títulos), **Instrument Sans** (texto) e **IBM Plex Mono** (rótulos e dados).
- Linhas finas, numeração de seções, tabela e cards com bordas discretas, sem gradientes ou efeitos decorativos.
- Menu compacto com botão de abertura em telas de até 768px, além da versão empilhada exigida no roteiro.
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
- CSS validado no W3C CSS Validator sem erros. Restam 4 alertas informativos do próprio validador sobre variáveis CSS ("not statically checked"), inerentes ao uso de variáveis exigido na atividade.

## Validação

- HTML: <https://validator.w3.org/>
- CSS: <https://jigsaw.w3.org/css-validator/>

## Autor

**Caio Miguel Dias Pereira** — Montes Claros/MG
GitHub: <https://github.com/CaimDeLaMancha>

---

Projeto acadêmico desenvolvido para a disciplina de Linguagem de Programação para Web.
