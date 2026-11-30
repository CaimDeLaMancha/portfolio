/* =====================================================================
   PORTFÓLIO PESSOAL E PROFISSIONAL
   Arquivo: js/script.js
   Responsabilidades:
     1. Validar o formulário de contato sem recarregar a página
     2. Abrir e fechar o menu em telas pequenas
     3. Destacar no menu a seção que está sendo lida
     4. Atualizar o ano e o horário local no rodapé
   ===================================================================== */

/* ---------- 1. Formulário de contato ---------- */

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

if (formulario) {
  formulario.addEventListener("submit", function (evento) {
    // Impede o recarregamento padrão da página.
    evento.preventDefault();

    // Captura os valores digitados, removendo espaços nas extremidades.
    const nome = campoNome.value.trim();
    const email = campoEmail.value.trim();
    const mensagem = campoMensagem.value.trim();

    // Campos obrigatórios vazios.
    if (nome === "" || email === "" || mensagem === "") {
      mostrarMensagem(
        "Por favor, preencha seu nome, e-mail e mensagem corretamente.",
        "erro"
      );
      return;
    }

    // Formato do e-mail.
    if (!emailValido(email)) {
      mostrarMensagem("Informe um e-mail válido, como nome@exemplo.com.", "erro");
      campoEmail.focus();
      return;
    }

    // Sucesso: mensagem personalizada e limpeza dos campos.
    mostrarMensagem(
      "Obrigado pelo contato, " + nome + "! Sua mensagem foi registrada com sucesso.",
      "sucesso"
    );

    formulario.reset();
  });
}

/* ---------- 2. Menu em telas pequenas ---------- */

const cabecalho = document.querySelector(".topo");
const botaoMenu = document.querySelector(".menu-toggle");
const menu = document.getElementById("menu-principal");

function fecharMenu() {
  if (!cabecalho || !botaoMenu) return;
  cabecalho.classList.remove("menu-aberto");
  botaoMenu.setAttribute("aria-expanded", "false");
}

if (cabecalho && botaoMenu && menu) {
  botaoMenu.addEventListener("click", function () {
    const aberto = cabecalho.classList.toggle("menu-aberto");
    botaoMenu.setAttribute("aria-expanded", aberto ? "true" : "false");
  });

  menu.addEventListener("click", function (evento) {
    if (evento.target.closest("a")) {
      fecharMenu();
    }
  });

  document.addEventListener("keydown", function (evento) {
    if (evento.key === "Escape") {
      fecharMenu();
    }
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 768) {
      fecharMenu();
    }
  });
}

/* ---------- 3. Seção ativa no menu ---------- */

const linksMenu = document.querySelectorAll('nav a[href^="#"]');
const secoes = document.querySelectorAll("main section[id]");

if ("IntersectionObserver" in window && secoes.length > 0) {
  const observadorSecoes = new IntersectionObserver(
    function (entradas) {
      entradas.forEach(function (entrada) {
        if (!entrada.isIntersecting) return;

        const id = "#" + entrada.target.id;

        linksMenu.forEach(function (link) {
          if (link.getAttribute("href") === id) {
            link.setAttribute("aria-current", "location");
          } else {
            link.removeAttribute("aria-current");
          }
        });
      });
    },
    { rootMargin: "-45% 0px -50% 0px", threshold: 0 }
  );

  secoes.forEach(function (secao) {
    observadorSecoes.observe(secao);
  });
}

/* ---------- 4. Rodapé: ano e horário local ---------- */

const anoAtual = document.getElementById("ano-atual");

if (anoAtual) {
  anoAtual.textContent = new Date().getFullYear();
}

const horaLocal = document.getElementById("hora-local");

if (horaLocal) {
  const formatoHora = new Intl.DateTimeFormat("pt-BR", {
    hour: "2-digit",
    minute: "2-digit",
    timeZone: "America/Sao_Paulo",
  });

  const atualizarHora = function () {
    horaLocal.textContent = formatoHora.format(new Date());
  };

  atualizarHora();
  window.setInterval(atualizarHora, 60000);
}
