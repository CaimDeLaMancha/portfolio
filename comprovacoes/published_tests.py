import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(r"C:\Users\Administrador\Documents\portfolio")
COMPROVACOES = RAIZ / "comprovacoes"
SITE = "https://caimdelamancha.github.io/meu-portfolio/"

resultado = {}
erros_console = []
capturas = []

with sync_playwright() as p:
    navegador = p.chromium.launch(channel="msedge", headless=True)

    # ---------- Desktop ----------
    pagina = navegador.new_page(viewport={"width": 1440, "height": 900})
    pagina.on("console", lambda m: erros_console.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    pagina.on("pageerror", lambda e: erros_console.append(f"pageerror: {e}"))
    pagina.goto(SITE, wait_until="networkidle", timeout=90000)
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(800)

    resultado["desktop"] = pagina.evaluate(
        """() => {
            const ids = [...document.querySelectorAll('[id]')].map(e => e.id);
            const duplicados = ids.filter((id, i) => ids.indexOf(id) !== i);
            return {
                titulo: document.title,
                h1: document.querySelectorAll('h1').length,
                h2: document.querySelectorAll('h2').length,
                h3: document.querySelectorAll('h3').length,
                secoes: document.querySelectorAll('main > section').length,
                artigos: document.querySelectorAll('article').length,
                listas_ul: document.querySelectorAll('ul').length,
                listas_ol: document.querySelectorAll('ol').length,
                tabelas: document.querySelectorAll('table').length,
                formularios: document.querySelectorAll('form').length,
                cards: document.querySelectorAll('.cartao').length,
                imagens_ok: [...document.images].every(i => i.complete && i.naturalWidth > 0),
                imagens_sem_alt: [...document.images].filter(i => !i.alt.trim()).length,
                links_internos_ok: [...document.querySelectorAll('a[href^="#"]')].every(a => {
                    const id = a.getAttribute('href').slice(1);
                    return id !== '' && document.getElementById(id) !== null;
                }),
                ids_duplicados: duplicados,
                sem_rolagem_horizontal: document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1,
                fontes: {
                    display: document.fonts.check('700 100px "Big Shoulders Display"'),
                    texto: document.fonts.check('400 16px "Instrument Sans"'),
                    mono: document.fonts.check('400 12px "IBM Plex Mono"')
                },
                tamanho_h1: getComputedStyle(document.querySelector('h1')).fontSize,
                menu_altura: Math.round(document.querySelector('nav').getBoundingClientRect().height)
            };
        }"""
    )
    pagina.screenshot(path=str(COMPROVACOES / "04-site-desktop.png"), full_page=True)
    capturas.append("04-site-desktop.png")

    # ---------- Formulário ----------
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

    pagina.locator("#contato").scroll_into_view_if_needed()
    pagina.wait_for_timeout(400)
    pagina.screenshot(path=str(COMPROVACOES / "06-formulario-sucesso.png"))
    capturas.append("06-formulario-sucesso.png")
    pagina.close()

    # ---------- Larguras intermediárias e menu ----------
    for largura in (1280, 1024, 900, 820, 768, 390, 360):
        pg = navegador.new_page(viewport={"width": largura, "height": 900})
        pg.goto(SITE, wait_until="networkidle", timeout=90000)
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        dados = pg.evaluate(
            """() => ({
                overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                nav_altura: Math.round(document.querySelector('nav').getBoundingClientRect().height),
                menu_botao: getComputedStyle(document.querySelector('.menu-toggle')).display
            })"""
        )
        if largura <= 768:
            pg.click(".menu-toggle")
            pg.wait_for_timeout(500)
            dados["menu_aberto"] = pg.get_attribute(".menu-toggle", "aria-expanded")
            dados["menu_aberto_altura"] = round(
                pg.evaluate("document.querySelector('nav').getBoundingClientRect().height")
            )
            dados["menu_aberto_overflow"] = (
                pg.evaluate(
                    "document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1"
                )
            )
            dados["menu_aberto_visivel"] = pg.evaluate(
                "getComputedStyle(document.querySelector('nav')).visibility"
            )
            pg.click(".menu-toggle")
            pg.wait_for_timeout(400)
            dados["menu_fechado_altura"] = round(
                pg.evaluate("document.querySelector('nav').getBoundingClientRect().height")
            )
        resultado[f"largura_{largura}"] = dados
        pg.close()

    # ---------- Mobile ----------
    pagina = navegador.new_page(
        viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True
    )
    pagina.on("console", lambda m: erros_console.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    pagina.on("pageerror", lambda e: erros_console.append(f"pageerror: {e}"))
    pagina.goto(SITE, wait_until="networkidle", timeout=90000)
    pagina.evaluate("document.fonts.ready")
    pagina.wait_for_timeout(700)
    pagina.screenshot(path=str(COMPROVACOES / "05-site-mobile.png"), full_page=True)
    capturas.append("05-site-mobile.png")

    resultado["mobile_390"] = pagina.evaluate(
        """() => ({
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            colunas_hero: getComputedStyle(document.querySelector('.hero-base')).gridTemplateColumns,
            colunas_cards: getComputedStyle(document.querySelector('.grade-cards')).gridTemplateColumns,
            tamanho_h1: getComputedStyle(document.querySelector('h1')).fontSize,
            retrato: (() => { const b = document.querySelector('.retrato img').getBoundingClientRect(); return {w: Math.round(b.width), h: Math.round(b.height)}; })(),
            tabela_com_rolagem_propria: document.querySelector('.tabela-container').scrollWidth > document.querySelector('.tabela-container').clientWidth
        })"""
    )
    pagina.close()

    navegador.close()

resultado["erros_console"] = erros_console
resultado["capturas"] = capturas
resultado["url"] = SITE
resultado["data"] = time.strftime("%Y-%m-%d %H:%M:%S")

saida = COMPROVACOES / "resultados-publicado.json"
saida.write_text(json.dumps(resultado, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(resultado, ensure_ascii=False, indent=2))
