from selenium import webdriver 
driver = webdriver.Chrome() 
driver.get("https://coffee-cart.app/")  
from selenium.webdriver.common.by import By
import time
import os

def main():
    # Inicializar el navegador
    driver = webdriver.Chrome()
    driver.get("https://coffee-cart.app/")
    driver.maximize_window()

    # Esperar un poco a que cargue la página
    time.sleep(3)

    # Localizar el espresso (botón del posillo)
    espresso = driver.find_element(By.CSS_SELECTOR, "[data-test='Espresso']")

    # Hacer 3 clics en el espresso
    for i in range(3):
        espresso.click()
        print(f"Clic número {i+1} en Espresso")
        time.sleep(1)

    # Verificar que aparezca la notificación de promoción
    try:
        notification = driver.find_element(By.CLASS_NAME, "notification")
        print("Notificación encontrada:", notification.text)
    except:
        print("❌ No se encontró la notificación de promoción.")

    # Crear carpeta 'pantallazos' si no existe
    if not os.path.exists("pantallazos"):
        os.makedirs("pantallazos")

    # Guardar el pantallazo en formato .png
    screenshot_path = "pantallazos/Caso_Uso_1.png"
    driver.save_screenshot(screenshot_path)
    print(f"Pantallazo guardado en {screenshot_path}")

    # Cerrar navegador
    driver.quit()

if __name__ == "__main__":
    main()
