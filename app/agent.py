import base64
import os
import asyncio
from playwright.async_api import async_playwright
from openai import AsyncOpenAI

class BrowserAgent:
    def __init__(self):
        self.client = AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        self.playwright = None
        self.browser = None
        self.page = None

    async def start(self):
        if not self.playwright:
            self.playwright = await async_playwright().start()
            # Usamos argumentos para maximizar la ventana y parecer humanos
            self.browser = await self.playwright.chromium.launch(
                headless=False,
                args=["--start-maximized", "--disable-blink-features=AutomationControlled"]
            )
            user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
            # viewport=None permite que la ventana use el tamaño máximo real
            self.page = await self.browser.new_page(no_viewport=True, user_agent=user_agent)

    async def stop(self):
        if self.browser:
            await self.browser.close()
        if self.playwright:
            await self.playwright.stop()

    async def handle_popups(self):
        """Intenta cerrar cookies y modales de ubicación"""
        print("🧹 Verificando popups molestos...")
        try:
            # 1. Botón de aceptar cookies (común en Europa/Amazon.es)
            cookies = self.page.locator("#sp-cc-accept")
            if await cookies.is_visible():
                await cookies.click()
                print("🍪 Cookies aceptadas.")
                await asyncio.sleep(1)

            # 2. Modal de cambiar dirección (común en Amazon.com internacional)
            # Buscamos el botón 'Dismiss' o 'Not now'
            dismiss_location = self.page.locator('input[data-action-type="DISMISS"]')
            if await dismiss_location.is_visible():
                await dismiss_location.click()
                print("🌍 Modal de ubicación cerrado.")
                await asyncio.sleep(1)
                
            # 3. Otro tipo de botón de cerrar (la 'X' en modales)
            close_btn = self.page.locator("button[aria-label='Close']")
            if await close_btn.is_visible():
                await close_btn.click()
        except Exception as e:
            print(f"Info: No había popups o error leve: {e}")

    async def smart_scroll(self):
        print("📜 Bajando para cargar contenido...")
        try:
            # Bajamos un poco menos agresivo
            for i in range(2):
                await self.page.evaluate("window.scrollTo(0, document.body.scrollHeight * 0.6);")
                await asyncio.sleep(1)
            await self.page.evaluate("window.scrollTo(0, 0)")
            await asyncio.sleep(1)
        except:
            pass

    async def search_on_amazon(self, base_url: str, product_name: str):
        if not self.page:
            await self.start()

        print(f"🛒 Yendo a: {base_url}")
        try:
            await self.page.goto(base_url, timeout=60000)
            await self.page.wait_for_load_state("domcontentloaded")
            
            # --- LIMPIEZA DE POPUPS ANTES DE BUSCAR ---
            await self.handle_popups()

            # Detección básica de CAPTCHA
            if await self.page.locator("text=Type the characters").is_visible():
                return "Error: CAPTCHA detectado. Intenta cambiar de tienda (.es/.com)."

            # 1. Buscar
            print(f"⌨️ Buscando: '{product_name}'...")
            search_box = self.page.locator("#twotabsearchtextbox")
            await search_box.wait_for(state="visible", timeout=10000)
            await search_box.fill(product_name)
            await asyncio.sleep(1)
            await search_box.press("Enter")
            
            # 2. Esperar resultados
            print("👆 Esperando resultados...")
            await self.page.wait_for_load_state("domcontentloaded")
            await asyncio.sleep(3)  # Espera mayor para que JS de Amazon termine

            # Limpiamos popups otra vez
            await self.handle_popups()

            # 3. Seleccionar primer producto disponible
            # Selector universal: cualquier enlace de producto de Amazon
            selector_universal = 'a[href*="/dp/"]'
            
            try:
                # Espera explícita con timeout
                await self.page.wait_for_selector(selector_universal, state="visible", timeout=10000)
                
                # Contar productos encontrados
                count = await self.page.locator(selector_universal).count()
                print(f"✅ Encontrados {count} productos")
                
                if count == 0:
                    raise Exception("No hay productos en la página")
                
                # Scroll al primer elemento y click
                first_product = self.page.locator(selector_universal).first
                await first_product.scroll_into_view_if_needed()
                await asyncio.sleep(0.5)
                await first_product.click()
                
                print("✅ Click en primer producto realizado")

            except Exception as e:
                print(f"⚠️ Error al hacer click: {e}")
                await self.page.screenshot(path="debug_fail.png")
                return "No encontré resultados clicables. Mira 'debug_fail.png' en tu carpeta."

            await self.page.wait_for_load_state("domcontentloaded")
            await asyncio.sleep(2)  # Espera a que cargue la página del producto
            print("✅ Producto abierto.")
            return "OK"
            
        except Exception as e:
            print(f"❌ Error crítico: {e}")
            await self.page.screenshot(path="debug_crash.png")
            return f"Error navegación: {str(e)}"

    async def analyze_current_page(self, user_instructions: str):
        await self.handle_popups() # Cerrar popups antes de la foto final
        await self.smart_scroll()
        
        print("📸 Capturando pantalla...")
        try:
            screenshot_bytes = await self.page.screenshot(type="png", full_page=True)
        except:
            screenshot_bytes = await self.page.screenshot(type="png")

        base64_image = base64.b64encode(screenshot_bytes).decode('utf-8')

        response = await self.client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {
                    "role": "system",
                    "content": "Eres un asistente visual. Responde basándote solo en la imagen."
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": user_instructions}, 
                        {
                            "type": "image_url",
                            "image_url": {"url": f"data:image/png;base64,{base64_image}"},
                        },
                    ],
                }
            ],
            max_tokens=800,
        )
        return response.choices[0].message.content