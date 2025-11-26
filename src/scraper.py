import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.common.exceptions import TimeoutException

def iniciar_scraping():
    print("🚀 Iniciando Scraper v6 (Interacción Completa)...")
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(service=service, options=options)
    
    try:
        url = "https://escuelasegura.cdmx.gob.mx/public/escuelas/MapaEscuelas.xhtml?informacion=true"
        print(f"🌐 Entrando a: {url}")
        driver.get(url)
        
        wait = WebDriverWait(driver, 15)

        # --- 1. POPUP DE BIENVENIDA ---
        print("👀 Verificando popup...")
        try:
            wait_popup = WebDriverWait(driver, 5)
            # Buscamos botón continuar
            btn_continuar = wait_popup.until(EC.element_to_be_clickable((By.XPATH, "//*[contains(text(), 'Continuar')]")))
            btn_continuar.click()
            print("✅ Popup cerrado.")
            time.sleep(1)
        except TimeoutException:
            print("⚠️ Sin popup, seguimos...")

        # --- 2. ABRIR FILTROS ---
        print("👀 Abriendo menú de filtros...")
        time.sleep(2)
        # ID de la imagen que encontraste primero
        btn_abrir_filtro = wait.until(EC.element_to_be_clickable((By.ID, "j_idt85")))
        btn_abrir_filtro.click()
        print("✅ Menú desplegado.")
        time.sleep(1) 

        # --- 3. SELECCIONAR 'TRÁMITES PENDIENTES' ---
        print("👀 Seleccionando filtro...")
        # XPath que encontraste para el checkbox
        chk_pendientes = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="frmEscuelas:cbxEscuelasPendientes"]/span')))
        chk_pendientes.click()
        print("✅ Checkbox activado.")
        time.sleep(1)

        # --- 4. CLIC EN MOSTRAR (TU NUEVO HALLAZGO) ---
        print("👀 Clic en 'Mostrar'...")
        # XPath exacto que encontraste para el botón final
        btn_mostrar = wait.until(EC.element_to_be_clickable((By.XPATH, '//*[@id="frmEscuelas:btnBuscar"]/span')))
        btn_mostrar.click()
        print("✅ ¡Búsqueda enviada!")

        # --- 5. ESPERAR Y FOTO ---
        print("⏳ Esperando 10 segundos a que el mapa se actualice...")
        time.sleep(10)
        
        # Guardamos la prueba del éxito
        driver.save_screenshot("victoria_final.png")
        print("📸 Captura 'victoria_final.png' guardada. ¡Ábrela para confirmar!")

    except Exception as e:
        print(f"❌ Error: {e}")
        driver.save_screenshot("error_fatal.png")
        
    finally:
        print("👋 Cerrando navegador...")
        driver.quit()

if __name__ == "__main__":
    iniciar_scraping()