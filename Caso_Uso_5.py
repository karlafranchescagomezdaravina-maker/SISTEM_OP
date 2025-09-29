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

    # Verificar el total del carrito sin hacer ninguna acción
    try:
        total = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        if "Total: $0.00" in total.text:
            print("✅ CP05 exitoso: El carrito está vacío al inicio")
        else:
            print(f"❌ CP05 fallido: Total inesperado. Se encontró: {total.text}")
    except:
        print("❌ CP05 fallido: No se pudo localizar el botón de total")

    # Crear carpeta 'pantallazos' si no existe
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    # Guardar pantallazo
    screenshot_path = "pantallazos/Caso_Uso_CP05.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    # Cerrar navegador
    driver.quit()

if __name__ == "__main__":
    main()