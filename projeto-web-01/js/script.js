/* =====================================================================
   PORTFÓLIO PESSOAL E PROFISSIONAL — CAIO MIGUEL
   Arquivo: js/script.js
   Responsabilidade: validar o formulário de contato e exibir uma
   mensagem de retorno sem recarregar a página.
   ===================================================================== */

// 1. Seleciona o formulário e os elementos que serão usados na lógica.
const formulario = document.getElementById("form-contato");
const mensagemRetorno = document.getElementById("mensagem-retorno");
const campoNome = document.getElementById("nome");
const campoEmail = document.getElementById("email");
const campoMensagem = document.getElementById("mensagem");

/**
 * Mostra uma mensagem na área de retorno e aplica a classe de estilo
 * correspondente ("erro" ou "sucesso").
 */
function mostrarMensagem(texto, tipo) {
  mensagemRetorno.textContent = texto;
  mensagemRetorno.className = tipo;
}

/**
 * Verifica se o e-mail tem um formato básico: algo@algo.algo
 */
function emailValido(email) {
  const formato = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
  return formato.test(email);
}

// 2. Escuta o evento de envio do formulário.
formulario.addEventListener("submit", function (evento) {
  // Impede o recarregamento padrão da página.
  evento.preventDefault();

  // 3. Captura os valores digitados, removendo espaços nas extremidades.
  const nome = campoNome.value.trim();
  const email = campoEmail.value.trim();
  const mensagem = campoMensagem.value.trim();

  // 4. Validação: campos obrigatórios vazios.
  if (nome === "" || email === "" || mensagem === "") {
    mostrarMensagem(
      "Por favor, preencha seu nome, e-mail e mensagem corretamente.",
      "erro"
    );
    return;
  }

  // 5. Validação: formato do e-mail.
  if (!emailValido(email)) {
    mostrarMensagem("Informe um e-mail válido, como nome@exemplo.com.", "erro");
    campoEmail.focus();
    return;
  }

  // 6. Sucesso: mensagem personalizada e limpeza dos campos.
  mostrarMensagem(
    "Obrigado pelo contato, " + nome + "! Sua mensagem foi registrada com sucesso.",
    "sucesso"
  );

  formulario.reset();
});

// 7. Atualiza o ano do rodapé automaticamente.
const anoAtual = document.getElementById("ano-atual");

if (anoAtual) {
  anoAtual.textContent = new Date().getFullYear();
}
