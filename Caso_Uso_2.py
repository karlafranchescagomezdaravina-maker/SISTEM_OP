from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import os

def main():
    # Inicializar navegador
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    time.sleep(3)  # esperar a que cargue la página

    # Localizar espresso y hacer clic
    espresso = driver.find_element(By.CSS_SELECTOR, "[data-test='Espresso']")
    espresso.click()
    print("✔ Se hizo clic en Espresso para añadirlo a la carta.")

    time.sleep(2)

    # Verificar mensaje esperado
    try:
        # 👀 Aquí deberíamos encontrar el mensaje de confirmación
        mensaje = driver.find_element(By.CLASS_NAME, "notification")
        print("Mensaje mostrado en pantalla:", mensaje.text)

        if "Su expreso se ha añadido a la carta correctamente" in mensaje.text:
            print("✅ Caso de prueba CP02: Exitoso")
        else:
            print("❌ Caso de prueba CP02: Fallido (mensaje distinto al esperado)")

    except:
        print("❌ No se encontró ningún mensaje de confirmación.")

    # Crear carpeta pantallazos si no existe
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    # Guardar pantallazo
    screenshot_path = "pantallazos/Caso_Uso_2.png"
    driver.save_screenshot(screenshot_path)
    print(f"📸 Pantallazo guardado en {screenshot_path}")

    # Cerrar navegador
    driver.quit()

if __name__ == "__main__":
    main()
