from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import csv
import time

# preparar robot
service = Service(ChromeDriverManager().install())
options = webdriver.ChromeOptions()
driver = webdriver.Chrome(service=service, options=options)

url = "http://books.toscrape.com/" #web false de libros
print(f"🌐 Entrando a: {url}")
driver.get(url)
driver.maximize_window()

nombre_archivo = "reporte_libros.csv"
print(f"creando archivo {nombre_archivo}...")

with open(nombre_archivo, mode='w', newline='', encoding='utf-8') as archivo:
    escritor = csv.writer(archivo)
    escritor.writerow(["Titulo del Libro", "Precio", "Stock"])
    libros = driver.find_elements(By.CSS_SELECTOR, "article.product_pod")
    
    print(f"se encontro {len(libros)} libros")
    print("se extrae datos..")

    for libro in libros:
        try:
            elemento_titulo = libro.find_element(By.CSS_SELECTOR, "h3 > a")
            titulo = elemento_titulo.get_attribute("title")
            elemento_precio = libro.find_element(By.CSS_SELECTOR, ".price_color")
            precio = elemento_precio.text
            elemento_stock = libro.find_element(By.CSS_SELECTOR, ".instock.availability")
            stock = elemento_stock.text.strip()
            print(f"guardar {titulo}")
            escritor.writerow([titulo, precio, stock])
            
        except Exception as e:
            print(f"error con un libro {e}")

print("datos exportados")
time.sleep(5)
driver.quit()