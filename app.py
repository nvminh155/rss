from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

from selenium.common.exceptions import NoSuchElementException, ElementClickInterceptedException


import time
chromedriver_path = r"C:\chromedriver\chromedriver.exe"

# ------------------------------
# Chrome Options
# ------------------------------
# options = Options()
# options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"  # Chrome binary
# options.add_argument("--start-maximized")        # mở Chrome fullscreen
# options.add_argument("--no-sandbox")             # bypass OS security model
# options.add_argument("--disable-dev-shm-usage")  # giải quyết resource limit
# options.add_experimental_option("excludeSwitches", ["enable-automation"])
# options.add_experimental_option("useAutomationExtension", False)
# options.add_argument(r"--user-data-dir=C:\Users\MINH\AppData\Local\Google\Chrome\User Data")  # profile đã login
# options.add_argument(r"--profile-directory=Profile 1")  # profile riêng


options = Options()
options.binary_location = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
options.add_argument("--start-maximized")
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")
options.add_experimental_option("excludeSwitches", ["enable-automation"])
options.add_experimental_option("useAutomationExtension", False)

# Dùng profile riêng
options.add_argument(r"--user-data-dir=C:\ChromeSeleniumProfile")  # thư mục profile mới

# ChromeDriver path qua Service
service = Service(r"C:\chromedriver\chromedriver.exe")

# Khởi tạo driver
driver = webdriver.Chrome(service=service, options=options)
# driver = webdriver.Chrome(options=options, executable_path=r'C:\chromedriver\chromedriver.exe')
# driver.get('http://google.com/')

#specify the path to chromedriver.exe (download and save on your computer)
# service = Service(chromedriver_path)
# driver = webdriver.Chrome(service=service, options=options)


# driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

#open the webpage
driver.get("http://www.facebook.com")

#target username
# username = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='email']")))
# password = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "input[name='pass']")))

# #enter username and password
# username.clear()
# username.send_keys("realnobita1505@gmail.com")
# password.clear()
# password.send_keys("Flinh1505@@@")

#target the login button and click it
# button = WebDriverWait(driver, 2).until(EC.element_to_be_clickable((By.CSS_SELECTOR, "button[type='submit']"))).click()

#We are logged in!

def click_xem_them(element, pause=2):
    try:
        xem_them_buttons = element.find_elements(By.XPATH, ".//div[text()='Xem thêm']")
        for btn in xem_them_buttons:
            try:
              driver.execute_script("arguments[0].scrollIntoView(true);", btn)
              time.sleep(0.3)
              driver.execute_script("arguments[0].click();", btn)
              time.sleep(pause)
            except StaleElementReferenceException:
                print("Button đã bị stale, bỏ qua")
    except NoSuchElementException:
        pass

def run_data_of_the_page(pageUrl):

  n_scroll = 3
  driver.get(pageUrl)

  time.sleep(5)
  driver.execute_script("document.body.style.zoom='25%'")

  h1_element = driver.find_element(By.TAG_NAME, "h1")
  print("h1", h1_element.text)
  for _ in range(n_scroll):
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(3)

  # Sau đó lấy message như trước
  messages = driver.find_elements(By.XPATH, "//*[@data-ad-rendering-role='story_message']")

  for idx, msg in enumerate(messages, 1):
      # click_xem_them(msg, pause=2)
      content = msg.get_attribute("textContent")
      print(f"Post {idx}:\n{content}\n{'-'*50}")


list_page = ['https://www.facebook.com/tuoitredhthudaumot']
for pageUrl in list_page:
  run_data_of_the_page(pageUrl)

input("Nhấn Enter để đóng Chrome...")
driver.quit()