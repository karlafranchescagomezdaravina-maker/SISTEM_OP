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

    # Ingresar correo inválido
    try:
        correo_input = driver.find_element(By.ID, "email")
        correo_input.send_keys("Karengmail.com")
        print("📧 Correo ingresado: Karengmail.com")
    except:
        print("❌ No se encontró el campo de correo")

    time.sleep(1)

    # Oprimir el botón de envío para activar la validación
    try:
        submit_btn = driver.find_element(By.ID, "submit-payment")
        submit_btn.click()
        print("📤 Se hizo clic en el botón Submit")
    except:
        print("❌ No se encontró el botón Submit")

    # Esperar unos segundos para que el navegador muestre el aviso
    time.sleep(2)

    # Guardar pantallazo justo cuando el aviso está visible
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    screenshot_path = "pantallazos/Caso_Uso_CP06_ValidacionCorreo.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    driver.quit()

if __name__ == "__main__":
    main()