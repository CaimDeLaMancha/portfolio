# Auditoria UI/UX — Portfólio (assertiva)

**Data:** 01/12/2026 (ajuste pós-geração)  
**Escopo:** `projeto-web-01/index.html`, `projeto-web-01/css/style.css`, `projeto-web-01/js/script.js` (site estático).

## Resumo executivo

O site cumpre requisitos funcionais e semânticos do trabalho (estrutura, formulário com JS, responsividade básica, validação HTML/CSS). Em **percepção de produto**, porém, ele ainda apresenta sinais de **“AI slop” visual**: estética “editorial dark” genérica, hierarquia tipográfica exagerada em alguns pontos, uso de truques decorativos que competem com o conteúdo (faixa animada, coordenadas fictícias, monograma como placeholder remanescente conceitual) e uma identidade que não conta uma história única da pessoa. O resultado é legível, mas **pouco memorável** e com risco de soar como template sofisticado, não como portfólio autoral.

## O que funciona (manter)

- **Estrutura semântica clara**: `header/nav/main/section/article/footer`, navegação por âncoras com rótulos numerados, link “pular para o conteúdo”.
- **Acessibilidade básica sólida**: `aria-labelledby`, `aria-live` no retorno do formulário, `role="status"`, `aria-expanded` no menu mobile, foco visível, suporte a `prefers-reduced-motion` (desliga scroll suave e animação da faixa).
- **Formulário**: validação no cliente com mensagens explícitas, sem recarregar; aviso honesto de que não envia ao servidor (bom para expectativa).
- **Responsividade**: testes automatizados (Playwright, viewport 1440/768/390) sem rolagem horizontal; menu colapsa em mobile.
- **Performance mental**: paleta com poucas cores, contraste geralmente aceitável em textos principais.

## Problemas de UX (uso real)

1. **Falta de “prove it”**: projetos mostram descrições, mas faltam **links funcionais para demos/repositórios reais** (um card aponta para repositório genérico; o outro diz apenas “desenvolvido para a disciplina”). Em portfólio, isso reduz credibilidade.
2. **Tabela de “Horários de disponibilidade”** é um requisito formal, mas como conteúdo de portfólio pode parecer estranho ou artificial se não for verdadeiramente útil. Precisa de copy honesto (já tentamos) e, idealmente, **contato preferencial** em vez de grade genérica.
3. **Múltiplos caminhos de contato implícitos**: só formulário + GitHub no rodapé; não há e-mail visível, LinkedIn (se existir) ou outra forma clara. Para um jovem aprendiz, isso pode limitar oportunidades.
4. **Idioma misto sutil**: `lang="pt-BR"` correto, mas alguns textos usam termos soltos em inglês (“slide para ver mais”, “↗”, “GitHub”) — aceitável, mas deve ser consistente (ou traduzir).
5. **Feedback do formulário**: sucesso mostra nome do usuário na mensagem — bom. Erro genérico para campos vazios lista três campos; poderia indicar campo a campo (melhor UX), mas exige mudança de JS/markup.
6. **Navegação**: âncoras longas funcionam; em mobile, o menu abre com JS — bom. Contudo, o cabeçalho é “sticky”; sem sombra/transição clara, pode confundir profundidade em alguns temas — minor.
7. **Download/print não pensado**: não há versão “imprimir” ou PDF; para processos seletivos, um currículo em PDF linkado ajuda.

## Problemas de UI (visual)

1. **Assinatura “editorial dark” de tendência genérica**: fundo quase preto, laranja como único acento, tipografia display condensada (Big Shoulders), faixas em maiúsculas, números de seção grandes. Isso se tornou comum em portfólios “dev cool”; para este projeto corre o risco de parecer **molde, não marca pessoal**.
2. **Hero sobrecarregado em ruído**: nome gigantesco + bloco lateral com “monograma CM”, coordenadas geográficas (“16° 43’ S…”), hora local no rodapé — elementos que **não servem ao objetivo** (apresentar o profissional) e aumentam a sensação de “template”.
3. **Faixa animada (ticker)** repete tecnologias; é decorativa e pode distrair; em alguns contextos sugere preenchimento de espaço.
4. **Foto de perfil**: agora sem filtro preto/branco (cor natural) — melhoria. Ainda pode beneficiar de recorte/nível profissional e de um `alt` mais objetivo (o texto atual é longo e “meta”).
5. **Cards e tabelas**: estilo consistente, mas **muito uniforme** (mesmo tratamento para competências, projetos, experiência). Falta hierarquia visual entre “projeto principal” e demais.
6. **Tipografia**: Instrument Sans + Big Shoulders é uma combinação válida, mas títulos muito condensados em alguns tamanhos podem reduzir legibilidade em telas pequenas; o “.” laranja no final do nome é um truque gráfico que pode parecer forçado.
7. **Dark mode único**: não há alternativa clara; usuários em ambientes muito claros podem ter fadiga. Se o público-alvo for recrutadores em escritório, vale testar.

## Problemas de “AI slop” (sinais específicos)

- Excesso de **rótulos em maiúsculas + mono** em tudo (parece “design system de tutorial”).
- **Narrativa vazia** em partes: frases genéricas (“gosto de entender como as páginas funcionam…” é honesta, mas comum).
- **Elementos decorativos sem função** (coordenadas, relógio no rodapé como “produto”, faixas infinitas) que imitam sites de agências.
- **Consistência superficial**: tudo alinhado a um estilo, mas sem provas concretas (métricas, resultados, links vivos, depoimentos não existem — o que é ok se não inventar).

## Recomendações priorizadas

### P0 (antes de divulgar amplamente)
1. **Substituir/remover elementos decorativos inúteis**: coordenadas, hora local no rodapé (ou justificar), faixa ticker (avaliar), “monograma CM” se a foto for real.
2. **Tornar projetos verificáveis**: links para repositórios reais, deploys, ou texto honesto “código não público / em desenvolvimento” com clareza.
3. **Contato**: adicionar e-mail visível (ou `mailto:`) e LinkedIn se houver; manter formulário como complemento.
4. **Revisar copy** para remover clichês e descrever **conquistas concretas** (ex.: “implementei X no curso”, “corrigi Y bugs”, “projeto publicado em Z”).

### P1 (melhoria de marca)
1. **Escolher uma direção visual mais sua**: menos “editorial de revista de design”, mais limpa ou com uma cor/tema que combine com você (pode ser claro e minimal, ou outro acento). Definir 2–3 princípios.
2. **Hierarquia de projetos**: destacar o portfólio como “meta-projeto” e dar mais espaço ao que tem resultado (mesmo que acadêmico).
3. **Tabela de horários**: substituir por **“Como falar comigo”** (canais + disponibilidade em texto curto) ou remover se não agregar.
4. **Alt da foto**: encurtar para algo como “Foto de Caio Miguel Dias Pereira”.

### P2 (polimento)
1. Validação de campo a campo no formulário.
2. Link para currículo PDF (se existir).
3. Testar tema claro opcional (não obrigatório).

## Métricas de sucesso (qualitativas)

- Um recrutador entende em 10 segundos: quem você é, o que estuda/faz, e como te chamar.
- Não há elementos que “parecem de template” sem intenção explícita.
- Cada projeto tem evidência verificável ou limitação declarada com honestidade.

## Nota final

O projeto está **técnica e academicamente adequado**. O próximo salto é de **autenticidade e clareza de prova**: menos pose visual, mais fatos, links e voz própria.