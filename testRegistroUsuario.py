from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, random

# --- CONFIGURACIÓN DEL DRIVER ---
chrome_options = Options()
chrome_options.add_argument("--start-maximized")
# Si quieres ocultar el navegador (modo headless):
# chrome_options.add_argument("--headless=new")

service = Service("chromedriver.exe")  # asegúrate de tenerlo en el mismo directorio
driver = webdriver.Chrome(service=service, options=chrome_options)

# --- DATOS DEL TEST ---
URL_REGISTRO = "https://bati-duoc-rose.vercel.app/crear-cuenta"

# generamos un correo único cada ejecución
email = f"testuser{random.randint(1000,9999)}@gmail.com"
password = "clave123"
nombre = "Juan Tester"
region = "Región Metropolitana de Santiago"
comuna = "Lampa"

try:
    print("🚀 Iniciando prueba de registro de usuario...")
    driver.get(URL_REGISTRO)

    wait = WebDriverWait(driver, 10)

    # --- 1️⃣ Completar campos del formulario ---
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='text']")))

    # Nombre completo
    name_input = driver.find_element(By.ID, "name")
    name_input.find_element(By.TAG_NAME, "input").send_keys(nombre)

    # Correo
    email_input = driver.find_element(By.ID, "email").find_element(By.TAG_NAME, "input")
    email_input.send_keys(email)

    # Contraseña y confirmación
    password_input = driver.find_element(By.ID, "password").find_element(By.TAG_NAME, "input")
    confirm_input = driver.find_element(By.ID, "confirmar").find_element(By.TAG_NAME, "input")
    password_input.send_keys(password)
    confirm_input.send_keys(password)

    # Teléfono (opcional)
    tel_input = driver.find_element(By.ID, "telefono").find_element(By.TAG_NAME, "input")
    tel_input.send_keys("987654321")

    # Región
    region_select = driver.find_element(By.ID, "region").find_element(By.TAG_NAME, "select")
    region_select.click()
    region_option = region_select.find_element(By.XPATH, f"//option[text()='{region}']")
    region_option.click()

    # Comuna
    comuna_select = driver.find_element(By.ID, "comuna").find_element(By.TAG_NAME, "select")
    comuna_select.click()
    comuna_option = comuna_select.find_element(By.XPATH, f"//option[text()='{comuna}']")
    comuna_option.click()

    # --- 2️⃣ Enviar formulario ---
    submit_button = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
    submit_button.click()

    # --- 3️⃣ Esperar mensaje de éxito ---
    alert = wait.until(
        EC.presence_of_element_located((By.CSS_SELECTOR, ".alert"))
    )

    mensaje = alert.text.strip()
    print(f"🧾 Mensaje mostrado: {mensaje}")

    if "Registro exitoso" in mensaje:
        print("✅ TEST EXITOSO: El usuario fue registrado correctamente.")
    else:
        print("❌ TEST FALLÓ: No se detectó el mensaje de registro exitoso.")

    # --- 4️⃣ Guardar datos para test de login ---
    with open("credenciales_test.txt", "w") as f:
        f.write(f"{email},{password}\n")

finally:
    time.sleep(2)
    driver.quit()
