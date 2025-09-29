from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    # Inicializar el navegador
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    # Esperar a que cargue la página
    time.sleep(3)

    # Localizar y hacer clic en Mocha
    try:
        mocha = driver.find_element(By.CSS_SELECTOR, "[data-test='Mocha']")
        mocha.click()
        print("🟤 Clic en Mocha")
    except:
        print("❌ No se encontró el botón Mocha")

    time.sleep(1)

    # Localizar y hacer clic en Flat White
    try:
        flat_white = driver.find_element(By.CSS_SELECTOR, "[data-test='Flat_White']")
        flat_white.click()
        print("⚪ Clic en Flat White")
    except:
        print("❌ No se encontró el botón Flat White")

    time.sleep(2)

    # Verificar el total del carrito
    try:
        total = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        if "Total: $26.00" in total.text:
            print("✅ Total correcto en el carrito: $26.00")
        else:
            print(f"❌ Total incorrecto. Se encontró: {total.text}")
    except:
        print("❌ No se pudo localizar el botón de total")

    # Crear carpeta 'pantallazos' si no existe
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    # Guardar pantallazo
    screenshot_path = "pantallazos/Caso_Uso_CP04.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    # Cerrar navegador
    driver.quit()

if __name__ == "__main__":
    main()