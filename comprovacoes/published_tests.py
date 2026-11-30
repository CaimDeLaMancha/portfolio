import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
SITE = "https://caimdelamancha.github.io/meu-portfolio/"
HTML_VALIDATOR = "https://validator.w3.org/nu/?doc=https%3A%2F%2Fcaimdelamancha.github.io%2Fmeu-portfolio%2F"
CSS_VALIDATOR = "https://jigsaw.w3.org/css-validator/validator?uri=https%3A%2F%2Fcaimdelamancha.github.io%2Fmeu-portfolio%2Fcss%2Fstyle.css&profile=css3svg"
COMPROVACOES = RAIZ / "comprovacoes"

resultado = {}
erros_console = []

with sync_playwright() as p:
    navegador = p.chromium.launch(channel="msedge", headless=True)

    # ---------- Site publicado: desktop ----------
    pagina = navegador.new_page(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
    pagina.on("console", lambda msg: erros_console.append(f"{msg.type}: {msg.text}") if msg.type == "error" else None)
    pagina.on("pageerror", lambda exc: erros_console.append(f"pageerror: {exc}"))
    pagina.goto(SITE, wait_until="networkidle")
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(500)
    pagina.screenshot(path=str(COMPROVACOES / "04-site-desktop.png"), full_page=True)

    resultado["desktop"] = pagina.evaluate(
        """() => ({
            titulo: document.title,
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
            fonte_corpo: getComputedStyle(document.body).fontFamily
        })"""
    )

    # ---------- Formulário no site publicado ----------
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

    # ---------- Site publicado: tablet ----------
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

    # ---------- Site publicado: mobile ----------
    pagina = navegador.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True)
    pagina.goto(SITE, wait_until="networkidle")
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(500)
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

    # ---------- Prints dos validadores ----------
    # Os comprovantes 02 e 03 já foram gerados pelo envio dos arquivos.
    # A consulta por URL pública pode cair em desafio anti-robô do W3C,
    # então os resultados oficiais ficam registrados nos arquivos JSON.
    pagina = navegador.new_page(viewport={"width": 1200, "height": 900})
    try:
        pagina.goto(HTML_VALIDATOR, wait_until="domcontentloaded")
        pagina.wait_for_selector("text=Document checking completed", timeout=30000)
        pagina.wait_for_timeout(500)
        pagina.screenshot(path=str(COMPROVACOES / "02-html-validator.png"), full_page=False)
        resultado["validador_html"] = pagina.locator("body").inner_text()[:300]
    except Exception as exc:
        resultado["validador_html"] = f"captura por URL indisponível (desafio anti-robô): {exc}"

    try:
        pagina.goto(CSS_VALIDATOR, wait_until="domcontentloaded")
        pagina.wait_for_selector("text=CSS validada", timeout=30000)
        pagina.wait_for_timeout(500)
        pagina.screenshot(path=str(COMPROVACOES / "03-css-validator.png"), full_page=False)
        resultado["validador_css"] = pagina.locator("body").inner_text()[:300]
    except Exception as exc:
        resultado["validador_css"] = f"captura por URL indisponível (desafio anti-robô): {exc}"

    pagina.close()
    navegador.close()

resultado["erros_console"] = erros_console
resultado["url"] = SITE
resultado["data"] = time.strftime("%Y-%m-%d %H:%M:%S")

saida = COMPROVACOES / "resultados-publicado.json"
saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(resultado, ensure_ascii=False, indent=2))
