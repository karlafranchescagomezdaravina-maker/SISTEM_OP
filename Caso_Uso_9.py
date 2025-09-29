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

    # Agregar productos al carrito (ejemplo: 2 Cafe Latte)
    try:
        cafe_latte = driver.find_element(By.CSS_SELECTOR, "[data-test='Cafe_Latte']")
        for i in range(2):
            cafe_latte.click()
            print(f"☕ Producto agregado: Cafe Latte #{i+1}")
            time.sleep(1)
    except:
        print("❌ No se encontró el botón Cafe Latte")
        driver.quit()
        return

    time.sleep(1)

    # Hover sobre el campo Total
    try:
        total_field = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        actions = ActionChains(driver)
        actions.move_to_element(total_field).perform()
        print("🖱️ Hover realizado sobre el campo Total")
    except:
        print("❌ No se encontró el campo Total")

    time.sleep(2)

    # Verificar si aparecen los productos para eliminar
    try:
        items = driver.find_elements(By.CLASS_NAME, "cart-item")
        if items:
            print(f"🧾 Productos visibles en el carrito: {len(items)}")
            # Intentar eliminar el primero
            try:
                delete_btn = items[0].find_element(By.CLASS_NAME, "remove")
                delete_btn.click()
                print("🗑️ Producto eliminado del carrito")
            except:
                print("⚠️ No se encontró botón de eliminar en el primer producto")
        else:
            print("❌ No se mostraron productos al hacer hover")
    except:
        print("❌ No se pudo acceder a los productos del carrito")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP09.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()