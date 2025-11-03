from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time, sys, random

# --- CONFIGURACIÓN ---
CHROMEDRIVER = "chromedriver.exe"  # asegúrate que esté en la misma carpeta o usa ruta absoluta
URL_LOGIN = "https://bati-duoc-rose.vercel.app/inicio-sesion"

# Credenciales “válidas en formato” pero inexistentes
random_domain = f"inexistente{random.randint(1,9999)}.com"
TEST_EMAIL = f"usuario_test@{random_domain}"
TEST_PASSWORD = "abcdef7"  # puedes cambiar a 7 o menos caracteres si quieres

# Mensaje esperado cuando la cuenta no existe
ERROR_ESPERADO = "El correo o la contraseña son incorrectos."

# Ajusta esto para ver más lento/rápido el tipeo (segundos entre cada carácter)
TYPING_DELAY = 0.18

chrome_options = Options()
chrome_options.add_argument("--start-maximized")
service = Service(CHROMEDRIVER)
driver = webdriver.Chrome(service=service, options=chrome_options)

def slow_type(element, text, delay=TYPING_DELAY):
    """Escribe 'text' en el elemento carácter por carácter con una pausa."""
    try:
        element.click()
    except:
        pass
    for ch in text:
        element.send_keys(ch)
        time.sleep(delay)

try:
    print("🚀 Abriendo la página de inicio de sesión...")
    driver.get(URL_LOGIN)

    wait = WebDriverWait(driver, 10)
    print("🧹 Limpiando localStorage y sessionStorage para asegurar que no haya usuarios guardados...")
    # Ejecutar limpieza de storage en el contexto de la página
    driver.execute_script("window.localStorage.clear(); window.sessionStorage.clear();")
    # Eliminar cookies por si acaso
    driver.delete_all_cookies()
    # Refrescar la página para que la app se inicialice sin datos
    driver.refresh()
    time.sleep(0.6)

    print("⌛ Esperando que carguen los campos...")

    # --- Encontrar inputs ---
    try:
        email_input = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "input[type='email']")))
        password_input = driver.find_element(By.CSS_SELECTOR, "input[type='password']")
        submit_btn = driver.find_element(By.XPATH, "//button[contains(text(),'Ingresar')]")
        print("✅ Campos encontrados correctamente.")
    except Exception as e:
        print(f"❌ No se encontraron los elementos: {e}")
        sys.exit(1)

    # --- Completar campos CON tipeo lento ---
    print(f"✍️ Escribiendo email: {TEST_EMAIL}")
    slow_type(email_input, TEST_EMAIL)

    print(f"✍️ Escribiendo contraseña: {'*' * len(TEST_PASSWORD)}")
    slow_type(password_input, TEST_PASSWORD)

    # Pequeña pausa antes de enviar
    time.sleep(0.6)
    submit_btn.click()
    print("🖱 Clic en botón Ingresar...")

    # --- Esperar mensaje de error ---
    try:
        alert = wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".alert")))
        mensaje = alert.text.strip()
        print(f"🧾 Mensaje mostrado: {mensaje}")

        # Validación: el test negativo pasa si aparece el mensaje de error
        if ERROR_ESPERADO in mensaje:
            print("✅ TEST NEGATIVO EXITOSO: la app rechazó las credenciales inexistentes correctamente.")
        else:
            print("❌ TEST FALLÓ: mensaje diferente al esperado.")
    except Exception as e:
        print(f"❌ No apareció el mensaje de error: {e}")

finally:
    print("🧹 Cerrando navegador...")
    time.sleep(2)
    driver.quit()
    input("Presiona ENTER para cerrar la terminal...")
