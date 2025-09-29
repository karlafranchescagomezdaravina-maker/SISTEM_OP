from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)

    # Clic en el botón de Total para mostrar el formulario
    try:
        checkout_btn = driver.find_element(By.CSS_SELECTOR, "[data-test='checkout']")
        checkout_btn.click()
        print("🛒 Se hizo clic en el botón de Total")
    except:
        print("❌ No se encontró el botón de Total")
        driver.quit()
        return

    time.sleep(1)

    # Ingresar nombre válido
    try:
        nombre_input = driver.find_element(By.ID, "name")
        nombre_input.send_keys("Karen")
        print("📝 Nombre ingresado: Karen")
    except:
        print("❌ No se encontró el campo de nombre")

    # Ingresar correo con tilde
    try:
        correo_input = driver.find_element(By.ID, "email")
        correo_input.send_keys("Karéngmail.com")
        print("📧 Correo ingresado: Karéngmail.com")
    except:
        print("❌ No se encontró el campo de correo")

    time.sleep(1)

    # Enviar formulario
    try:
        submit_btn = driver.find_element(By.ID, "submit-payment")
        submit_btn.click()
        print("📤 Se hizo clic en el botón Submit")
    except:
        print("❌ No se encontró el botón Submit")

    time.sleep(2)

    # Verificar mensaje de error por correo inválido
    try:
        error_msg = driver.find_element(By.CLASS_NAME, "error-message")
        if "no está completa" in error_msg.text.lower() or "@" not in "Karéngmail.com":
            print(f"✅ CP14 exitoso: Mensaje mostrado → {error_msg.text}")
        else:
            print(f"⚠️ Mensaje inesperado → {error_msg.text}")
    except:
        print("❌ CP14 fallido: No se mostró mensaje de error por correo inválido")

    # Guardar pantallazo
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP14.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()