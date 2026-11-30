import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SITE = "http://127.0.0.1:5500/projeto-web-01/"
COMPROVACOES = RAIZ / "comprovacoes"

resultado = {}
erros_console = []

with sync_playwright() as p:
    navegador = p.chromium.launch(channel="msedge", headless=True)

    # ---------- Wireframe ----------
    pagina = navegador.new_page(viewport={"width": 1200, "height": 900}, device_scale_factor=1)
    pagina.goto((COMPROVACOES / "wireframe.html").as_uri())
    pagina.wait_for_timeout(400)
    pagina.screenshot(path=str(COMPROVACOES / "01-wireframe.png"), full_page=True)
    pagina.close()

    # ---------- Site: desktop ----------
    pagina = navegador.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pagina.on("console", lambda msg: erros_console.append(f"{msg.type}: {msg.text}") if msg.type == "error" else None)
    pagina.on("pageerror", lambda exc: erros_console.append(f"pageerror: {exc}"))
    pagina.goto(SITE, wait_until="networkidle")
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(600)
    pagina.screenshot(path=str(COMPROVACOES / "04-site-desktop.png"), full_page=True)

    resultado["desktop"] = pagina.evaluate(
        """() => ({
            h1: document.querySelectorAll('h1').length,
            secoes: document.querySelectorAll('main > section').length,
            artigos: document.querySelectorAll('article').length,
            listas_ul: document.querySelectorAll('ul').length,
            listas_ol: document.querySelectorAll('ol').length,
            tabelas: document.querySelectorAll('table').length,
            formularios: document.querySelectorAll('form').length,
            imagens_ok: [...document.images].every(i => i.complete && i.naturalWidth > 0),
            links_internos_ok: [...document.querySelectorAll('a[href^="#"]')].every(a => {
                const id = a.getAttribute('href').slice(1);
                return id !== '' && document.getElementById(id) !== null;
            }),
            sem_rolagem_horizontal: document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1,
            fonte_corpo: getComputedStyle(document.body).fontFamily,
            largura_conteudo: document.querySelector('main').getBoundingClientRect().width
        })"""
    )

    # ---------- Testes funcionais do formulário ----------
    def estado_form():
        return pagina.evaluate(
            """() => ({
                texto: document.getElementById('mensagem-retorno').textContent.trim(),
                classe: document.getElementById('mensagem-retorno').className,
                nome: document.getElementById('nome').value,
                email: document.getElementById('email').value,
                mensagem: document.getElementById('mensagem').value
            })"""
        )

    pagina.evaluate("window.__naoRecarregou = true")

    pagina.click("button[type=submit]")
    pagina.wait_for_timeout(150)
    resultado["form_vazio"] = estado_form()

    pagina.fill("#nome", "Maria Silva")
    pagina.fill("#email", "email-invalido")
    pagina.fill("#mensagem", "Mensagem de teste")
    pagina.click("button[type=submit]")
    pagina.wait_for_timeout(150)
    resultado["form_email_invalido"] = estado_form()
    resultado["foco_email"] = pagina.evaluate("document.activeElement.id")

    pagina.fill("#email", "maria@exemplo.com")
    pagina.click("button[type=submit]")
    pagina.wait_for_timeout(150)
    resultado["form_valido"] = estado_form()
    resultado["nao_recarregou"] = pagina.evaluate("window.__naoRecarregou === true")
    pagina.screenshot(path=str(COMPROVACOES / "06-formulario-sucesso.png"), full_page=False)

    # ---------- Site: largura intermediária ----------
    pagina.set_viewport_size({"width": 768, "height": 900})
    pagina.wait_for_timeout(300)
    resultado["tablet_768"] = pagina.evaluate(
        """() => ({
            sem_rolagem_horizontal: document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1,
            menu_vertical: getComputedStyle(document.querySelector('nav ul')).flexDirection,
            colunas_hero: getComputedStyle(document.querySelector('.hero')).gridTemplateColumns
        })"""
    )

    pagina.close()

    # ---------- Site: mobile ----------
    pagina = navegador.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True)
    pagina.goto(SITE, wait_until="networkidle")
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(600)
    pagina.screenshot(path=str(COMPROVACOES / "05-site-mobile.png"), full_page=True)
    resultado["mobile_390"] = pagina.evaluate(
        """() => ({
            sem_rolagem_horizontal: document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1,
            menu_vertical: getComputedStyle(document.querySelector('nav ul')).flexDirection,
            colunas_hero: getComputedStyle(document.querySelector('.hero')).gridTemplateColumns,
            largura_main: document.querySelector('main').getBoundingClientRect().width,
            largura_viewport: document.documentElement.clientWidth
        })"""
    )
    pagina.close()
    navegador.close()

resultado["erros_console"] = erros_console
resultado["data"] = time.strftime("%Y-%m-%d %H:%M:%S")
print(json.dumps(resultado, ensure_ascii=False, indent=2))
