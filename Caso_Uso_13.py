from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Hacer 100 clics en Cafe Latte
    try:
        cafe_latte = driver.find_element(By.CSS_SELECTOR, "[data-test='Cafe_Latte']")
        for i in range(100):
            cafe_latte.click()
            print(f"☕ Clic #{i+1} en Cafe Latte")
            time.sleep(0.1)
    except:
        print("❌ No se encontró el botón Cafe Latte")
        driver.quit()
        return

    time.sleep(2)

    # Verificar si aparece mensaje de límite
    try:
        mensaje = driver.find_element(By.CLASS_NAME, "error-message")
        if "límite máximo" in mensaje.text.lower():
            print(f"✅ CP13 exitoso: Mensaje mostrado → {mensaje.text}")
        else:
            print(f"⚠️ Mensaje inesperado → {mensaje.text}")
    except:
        print("❌ CP13 fallido: No se mostró mensaje de límite")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP13.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()