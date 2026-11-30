from pathlib import Path
from playwright.sync_api import sync_playwright

RAIZ = Path(__file__).resolve().parent.parent
COMPROVACOES = RAIZ / "comprovacoes"
HTML = RAIZ / "projeto-web-01" / "index.html"
CSS = RAIZ / "projeto-web-01" / "css" / "style.css"

with sync_playwright() as p:
    navegador = p.chromium.launch(channel="msedge", headless=True)
    pagina = navegador.new_page(viewport={"width": 1200, "height": 900})

    # ----- HTML -----
    pagina.goto("https://validator.w3.org/", wait_until="domcontentloaded")
    pagina.set_input_files("#uploaded_file", str(HTML))
    with pagina.expect_navigation():
        pagina.locator("#uploaded_file").evaluate("el => el.form.submit()")
    pagina.wait_for_load_state("networkidle")
    pagina.wait_for_timeout(800)
    print("HTML:", pagina.locator("body").inner_text()[:600].replace("\n", " | "))
    pagina.screenshot(path=str(COMPROVACOES / "02-html-validator.png"), full_page=False)

    # ----- CSS -----
    pagina.goto("https://jigsaw.w3.org/css-validator/", wait_until="domcontentloaded")
    pagina.set_input_files("#file", str(CSS))
    with pagina.expect_navigation():
        pagina.locator("#file").evaluate("el => el.form.submit()")
    pagina.wait_for_load_state("networkidle")
    pagina.wait_for_timeout(800)
    print("CSS:", pagina.locator("body").inner_text()[:600].replace("\n", " | "))
    pagina.screenshot(path=str(COMPROVACOES / "03-css-validator.png"), full_page=False)

    pagina.close()
    navegador.close()
