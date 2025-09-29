from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver import ActionChains
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Doble clic en Cafe Latte para activar la opción de taza extra
    try:
        cafe_latte = driver.find_element(By.CSS_SELECTOR, "[data-test='Cafe_Latte']")
        actions = ActionChains(driver)
        actions.double_click(cafe_latte).perform()
        print("☕ Doble clic en Cafe Latte")
    except:
        print("❌ No se encontró el botón Cafe Latte")
        driver.quit()
        return

    time.sleep(2)

    # Verificar si aparece la taza extra (Discounted Mocha)
    try:
        taza_extra = driver.find_element(By.CSS_SELECTOR, "[data-test='(Discounted)_Mocha']")
        print("🟤 Taza extra disponible: (Discounted) Mocha")
    except:
        print("❌ CP08 fallido: No se encontró la taza extra")

    # Verificar el total actualizado
    try:
        total = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        print(f"💰 Total actualizado: {total.text}")
    except:
        print("❌ No se pudo verificar el total del pedido")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP08.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()