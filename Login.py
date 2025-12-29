from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time

#preparar robot
service = Service(ChromeDriverManager().install())
driver = webdriver.Chrome(service=service)

url = "https://the-internet.herokuapp.com/login" #web para desarrolladores y hackers, es segura
driver.get(url)
driver.maximize_window()
print("pagina cargada")

time.sleep(1) 
try:
    caja_usuario = driver.find_element(By.ID, "username")
    caja_usuario.send_keys("tomsmith") # ususario de preuba para la web

    time.sleep(1)
    caja_password = driver.find_element(By.ID, "password")
    caja_password.send_keys("SuperSecretPassword!") # Contraseña de prueba para la web

    time.sleep(1)
    boton_login = driver.find_element(By.CSS_SELECTOR, "button.radius")
    boton_login.click()
    time.sleep(2)
    url_actual = driver.current_url
    
    if "secure" in url_actual:
        print("login exitoso")
        mensaje = driver.find_element(By.ID, "flash").text
        print(f"mensaje del sitio: {mensaje}")
        
    else:
        print("fallo el login")

except Exception as e:
    print(f"ocurrio un error: {e}")

print("cerrando")
time.sleep(5)
driver.quit()