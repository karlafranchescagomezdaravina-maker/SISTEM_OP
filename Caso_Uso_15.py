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

    # Clic derecho sobre Flat White
    try:
        flat_white = driver.find_element(By.CSS_SELECTOR, "[data-test='Flat_White']")
        actions = ActionChains(driver)
        actions.context_click(flat_white).perform()
        print("🖱️ Clic derecho sobre Flat White")
    except:
        print("❌ No se encontró la taza Flat White")
        driver.quit()
        return

    time.sleep(2)

    # Verificar si aparece el mensaje de confirmación
    try:
        confirm_popup = driver.find_element(By.CLASS_NAME, "context-menu")
        if "Add Flat White to the cart?" in confirm_popup.text:
            print(f"✅ CP15 exitoso: Mensaje mostrado → {confirm_popup.text}")
        else:
            print(f"⚠️ Mensaje inesperado → {confirm_popup.text}")
    except:
        print("❌ CP15 fallido: No se mostró el mensaje de confirmación")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP15.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()