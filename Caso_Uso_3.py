from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    # Inicializar navegador
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)  # Esperar carga

    # Localizar Cappuccino y hacer 3 clics
    cappuccino = driver.find_element(By.CSS_SELECTOR, "[data-test='Cappuccino']")
    for i in range(3):
        cappuccino.click()
        print(f"✔ Clic número {i+1} en Cappuccino")
        time.sleep(1)

    time.sleep(2)

    # Verificar carrito
    try:
        cart = driver.find_element(By.CLASS_NAME, "cart")

        # Capturar el texto del carrito
        cart_text = cart.text
        print("🛒 Carrito actual:")
        print(cart_text)

        # Validación
        if "Cappuccino" in cart_text and "3" in cart_text and "$57.00" in cart_text:
            print("✅ Caso de prueba CP03: Exitoso")
        else:
            print("❌ Caso de prueba CP03: Fallido (no coincide el total o las unidades)")

    except:
        print("❌ No se pudo acceder al carrito.")

    # Crear carpeta pantallazos si no existe
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    # Guardar pantallazo
    screenshot_path = "pantallazos/Caso_Uso_3.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    # Cerrar navegador
    driver.quit()

if __name__ == "__main__":
    main()
