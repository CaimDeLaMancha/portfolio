import json
import time
from pathlib import Path

from playwright.sync_api import sync_playwright

RAIZ = Path(r"C:\Users\Administrador\Documents\portfolio")
COMP = RAIZ / "comprovacoes"
SITE = "http://127.0.0.1:5500/"
saida = {}
erros_console = []


def sem_overflow(page):
    return page.evaluate(
        "document.documentElement.scrollWidth <= document.documentElement.clientWidth + 1"
    )


with sync_playwright() as p:
    navegador = p.chromium.launch(channel="msedge", headless=True)

    # Desktop 1440
    page = navegador.new_page(viewport={"width": 1440, "height": 900})
    page.on("console", lambda m: erros_console.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: erros_console.append(f"pageerror: {e}"))
    page.goto(SITE, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(800)

    saida["desktop"] = page.evaluate(
        """() => {
        const r = (sel) => { const e = document.querySelector(sel); if (!e) return null; const b = e.getBoundingClientRect(); return {x: Math.round(b.x), y: Math.round(b.y), w: Math.round(b.width), h: Math.round(b.height)}; };
        const h1 = document.querySelector('h1');
        const nome = getComputedStyle(h1);
        return {
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            h1_font: nome.fontFamily,
            h1_size: nome.fontSize,
            h1_peso: nome.fontWeight,
            h1_rect: r('h1'),
            main_rect: r('main'),
            nav_rect: r('nav'),
            nav_altura: Math.round(document.querySelector('nav').getBoundingClientRect().height),
            status_visivel: getComputedStyle(document.querySelector('.topo-status')).display,
            retrato_rect: r('.retrato img'),
            grid_colunas: getComputedStyle(document.querySelector('.grade-cards')).gridTemplateColumns,
            cards: document.querySelectorAll('.cartao').length,
            artigos: document.querySelectorAll('article').length,
            tabela_visivel: r('table'),
            fonte_display_ok: document.fonts.check('700 100px "Big Shoulders Display"'),
            fonte_texto_ok: document.fonts.check('400 16px "Instrument Sans"'),
            fonte_mono_ok: document.fonts.check('400 12px "IBM Plex Mono"')
        };
    }"""
    )
    page.screenshot(path=str(COMP / "04-site-desktop.png"), full_page=True)
    page.screenshot(path=str(COMP / "_hero-desktop.png"))

    # Formulário
    def estado_form():
        return page.evaluate(
            """() => ({
                texto: document.getElementById('mensagem-retorno').textContent.trim(),
                classe: document.getElementById('mensagem-retorno').className,
                nome: document.getElementById('nome').value,
                email: document.getElementById('email').value,
                mensagem: document.getElementById('mensagem').value
            })"""
        )

    page.evaluate("window.__naoRecarregou = true")
    page.click("button[type=submit]")
    page.wait_for_timeout(150)
    saida["form_vazio"] = estado_form()

    page.fill("#nome", "Maria Silva")
    page.fill("#email", "email-invalido")
    page.fill("#mensagem", "Mensagem de teste")
    page.click("button[type=submit]")
    page.wait_for_timeout(150)
    saida["form_email_invalido"] = estado_form()
    saida["foco_email"] = page.evaluate("document.activeElement.id")

    page.fill("#email", "maria@exemplo.com")
    page.click("button[type=submit]")
    page.wait_for_timeout(150)
    saida["form_valido"] = estado_form()
    saida["nao_recarregou"] = page.evaluate("window.__naoRecarregou === true")
    page.locator("#contato").scroll_into_view_if_needed()
    page.wait_for_timeout(400)
    page.screenshot(path=str(COMP / "06-formulario-sucesso.png"))
    page.close()

    # Larguras intermediárias
    for largura in (1280, 1024, 900, 820, 768, 360):
        pg = navegador.new_page(viewport={"width": largura, "height": 900})
        pg.goto(SITE, wait_until="networkidle")
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(400)
        dados = pg.evaluate(
            """() => ({
                overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
                nav_altura: Math.round(document.querySelector('nav').getBoundingClientRect().height),
                menu_botao: getComputedStyle(document.querySelector('.menu-toggle')).display,
                status: getComputedStyle(document.querySelector('.topo-status')).display
            })"""
        )
        dados["largura"] = largura
        # menu mobile
        if largura <= 768:
            pg.click(".menu-toggle")
            pg.wait_for_timeout(500)
            dados["menu_aberto_overflow"] = sem_overflow(pg)
            dados["menu_aberto_nav_altura"] = round(
                pg.evaluate("document.querySelector('nav').getBoundingClientRect().height")
            )
            dados["menu_aberto_visivel"] = pg.evaluate(
                "getComputedStyle(document.querySelector('nav')).visibility"
            )
            dados["menu_aberto_seta"] = pg.get_attribute(".menu-toggle", "aria-expanded")
            if largura == 390:
                pg.screenshot(path=str(COMP / "_menu-mobile.png"))
            pg.click(".menu-toggle")
            pg.wait_for_timeout(400)
            dados["menu_fechado_altura"] = round(
                pg.evaluate("document.querySelector('nav').getBoundingClientRect().height")
            )
        saida[f"largura_{largura}"] = dados
        pg.close()

    # Mobile 390
    page = navegador.new_page(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True)
    page.on("console", lambda m: erros_console.append(f"{m.type}: {m.text}") if m.type == "error" else None)
    page.on("pageerror", lambda e: erros_console.append(f"pageerror: {e}"))
    page.goto(SITE, wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(800)
    page.screenshot(path=str(COMP / "05-site-mobile.png"), full_page=True)
    saida["mobile"] = page.evaluate(
        """() => ({
            overflow: document.documentElement.scrollWidth - document.documentElement.clientWidth,
            h1_size: getComputedStyle(document.querySelector('h1')).fontSize,
            h1_rect: (() => { const b = document.querySelector('h1').getBoundingClientRect(); return {x: Math.round(b.x), w: Math.round(b.width)}; })(),
            colunas_hero: getComputedStyle(document.querySelector('.hero-base')).gridTemplateColumns,
            colunas_cards: getComputedStyle(document.querySelector('.grade-cards')).gridTemplateColumns,
            retrato: (() => { const b = document.querySelector('.retrato img').getBoundingClientRect(); return {w: Math.round(b.width), h: Math.round(b.height)}; })(),
            tabela_rolagem: document.querySelector('.tabela-container').scrollWidth > document.querySelector('.tabela-container').clientWidth,
            altura_total: document.documentElement.scrollHeight
        })"""
    )
    page.close()

    navegador.close()

saida["console"] = erros_console
saida["data"] = time.strftime("%Y-%m-%d %H:%M:%S")
(COMP / "resultados-local.json").write_text(
    json.dumps(saida, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(saida, ensure_ascii=False, indent=2))
