from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Clic en el botón de Total para mostrar los campos
    try:
        checkout_btn = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        checkout_btn.click()
        print("🛒 Se hizo clic en el botón de Total")
    except:
        print("❌ No se encontró el botón de Total")
        driver.quit()
        return

    time.sleep(1)

    # Ingresar nombre
    try:
        nombre_input = driver.find_element(By.ID, "name")
        nombre_input.send_keys("Karen")
        print("📝 Nombre ingresado: Karen")
    except:
        print("❌ No se encontró el campo de nombre")

    # Ingresar correo válido
    try:
        correo_input = driver.find_element(By.ID, "email")
        correo_input.send_keys("karen@gmail.com")
        print("📧 Correo ingresado: karen@gmail.com")
    except:
        print("❌ No se encontró el campo de correo")

    time.sleep(1)

    # Oprimir el botón de envío
    try:
        submit_btn = driver.find_element(By.ID, "submit-payment")
        submit_btn.click()
        print("📤 Se hizo clic en el botón Submit")
    except:
        print("❌ No se encontró el botón Submit")

    time.sleep(2)

    # Verificar si aparece el mensaje de error por carrito vacío
    try:
        mensaje = driver.find_element(By.CLASS_NAME, "error-message")
        if "no hay productos agregados" in mensaje.text.lower():
            print(f"✅ CP11 exitoso: Mensaje mostrado → {mensaje.text}")
        else:
            print(f"❌ CP11 fallido: Mensaje inesperado → {mensaje.text}")
    except:
        print("❌ CP11 fallido: No se mostró mensaje de validación por carrito vacío")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP11.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()