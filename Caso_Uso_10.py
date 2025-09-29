from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Agregar 1 Cafe Latte
    try:
        cafe_latte = driver.find_element(By.CSS_SELECTOR, "[data-test='Cafe_Latte']")
        cafe_latte.click()
        print("☕ Producto agregado: Cafe Latte")
    except:
        print("❌ No se encontró el botón Cafe Latte")
        driver.quit()
        return

    time.sleep(2)

    # Verificar total antes de refrescar
    try:
        total_before = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']").text
        print(f"💰 Total antes de refrescar: {total_before}")
    except:
        print("❌ No se pudo obtener el total antes de refrescar")
        driver.quit()
        return

    # Refrescar la página
    driver.refresh()
    print("🔄 Página refrescada")

    time.sleep(3)

    # Verificar total después de refrescar
    try:
        total_after = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']").text
        print(f"💰 Total después de refrescar: {total_after}")
        if total_before == total_after:
            print("✅ CP10 exitoso: El carrito se mantuvo tras el refresco")
        else:
            print("❌ CP10 fallido: El carrito se perdió tras el refresco")
    except:
        print("❌ No se pudo obtener el total después de refrescar")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP10.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()