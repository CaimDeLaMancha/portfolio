# Portfólio Pessoal e Profissional — Caio Miguel

Site de portfólio desenvolvido com **HTML5, CSS3 e JavaScript puro**, sem frameworks, como parte das atividades práticas do curso Técnico em Informática (turma INF04N).

## Site publicado

- **Portfólio:** <https://caimdelamancha.github.io/meu-portfolio/>
- **Repositório:** <https://github.com/CaimDeLaMancha/meu-portfolio>

## Sobre o projeto

O site reúne, em uma página única e responsiva:

- **Área pessoal:** apresentação, interesses, objetivos e formação.
- **Área profissional:** habilidades, experiência como jovem aprendiz e projetos.
- **Tabela** com a rotina semanal de estudos.
- **Formulário de contato** com validação e mensagem de retorno em JavaScript.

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
- Acessibilidade: link "pular para o conteúdo", foco visível, `aria-labelledby`, `aria-live` e `role="status"`.
- HTML validado no W3C Markup Validator sem erros ou avisos.
- CSS validado no W3C CSS Validator sem erros ou avisos.

## Validação

- HTML: <https://validator.w3.org/>
- CSS: <https://jigsaw.w3.org/css-validator/>

## Autor

**Caio Miguel Dias Pereira** — Montes Claros/MG
GitHub: <https://github.com/CaimDeLaMancha>

---

Projeto acadêmico desenvolvido para a disciplina de Linguagem de Programação para Web.
