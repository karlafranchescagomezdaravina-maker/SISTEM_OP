from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Hacer 3 clics en Cafe Latte
    try:
        cafe_latte = driver.find_element(By.CSS_SELECTOR, "[data-test='Cafe_Latte']")
        for i in range(3):
            cafe_latte.click()
            print(f"☕ Clic número {i+1} en Cafe Latte")
            time.sleep(1)
    except:
        print("❌ No se encontró el botón Cafe Latte")
        driver.quit()
        return

    time.sleep(2)

    # Verificar si aparece el botón de (Discounted) Mocha
    try:
        discounted_mocha = driver.find_element(By.CSS_SELECTOR, "[data-test='(Discounted)_Mocha']")
        print("🟤 CP07 exitoso: Botón de (Discounted) Mocha está visible")
    except:
        print("❌ CP07 fallido: No se encontró el botón de (Discounted) Mocha")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP07.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()