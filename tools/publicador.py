import asyncio
from playwright.async_api import async_playwright
from config import PUBLICADOR_URL, PUBLICADOR_PASSWORD

BASE_URL = "https://onrewire-panel.lucasguillermon.workers.dev"

async def publicar(
    formato: str,
    redes: list,
    copy: str,
    archivo: str = None,
    link: str = None,
    fecha: str = None,
    hora: str = None,
    publicar_ahora: bool = False
) -> bool:
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)  # headless=False para ver qué hace
        page = await browser.new_page()
        
        try:
            # paso 1 - login
            print("🌐 Abriendo el publicador...")
            await page.goto(BASE_URL)
            await page.wait_for_load_state("networkidle")
            
            # ingresa la clave
            await page.fill("input[type='password']", PUBLICADOR_PASSWORD)
            await page.click("button:has-text('Entrar')")
            await page.wait_for_load_state("networkidle")
            print("✅ Login exitoso")
            
            # paso 2 - nueva publicacion
            await page.click("a:has-text('Nueva publicación')")
            await page.wait_for_load_state("networkidle")
            print("✅ Nueva publicación abierta")
            
            # paso 3 - seccion 1: formato
            await page.click(f"text={formato}")
            print(f"✅ Formato seleccionado: {formato}")
            
            # paso 4 - seccion 2: redes sociales
            # desmarca todas primero
            await page.uncheck("input[name='networks'][value='instagram']")
            await page.uncheck("input[name='networks'][value='youtube']")
            await page.uncheck("input[name='networks'][value='tiktok']")

            # marca solo las que queremos
            for red in redes:
                await page.check(f"input[name='networks'][value='{red.lower()}']")
                print(f"✅ Red seleccionada: {red}")
            
            # paso 5 - seccion 3: copy y archivo
            await page.fill("textarea", copy)
            print("✅ Copy cargado")
            
            if link:
                await page.fill("input[placeholder*='link']", link)
            
            if archivo:
                await page.set_input_files("input[type='file']", archivo)
                print(f"✅ Archivo cargado: {archivo}")
                await page.wait_for_timeout(3000)  # espera que cargue
            
            # paso 6 - seccion 4: fecha y hora
            if publicar_ahora:
                checkbox = page.locator("input[type='checkbox']")
                await checkbox.check()
                print("✅ Publicar inmediatamente seleccionado")
            else:
                if fecha:
                    await page.fill("input[type='date']", fecha)
                if hora:
                    await page.fill("input[type='time']", hora)
                print(f"✅ Programado para {fecha} {hora}")
            
            # paso 7 - programar
            await page.click("button:has-text('Programar')")
            await page.wait_for_timeout(2000)
            print("✅ Publicación programada")
            
            return True
            
        except Exception as e:
            print(f"❌ Error al publicar: {e}")
            await page.screenshot(path="error_publicador.png")
            print("📸 Screenshot guardado en error_publicador.png")
            return False
            
        finally:
            await browser.close()