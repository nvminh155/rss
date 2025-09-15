from selenium import webdriver
from selenium.webdriver.common.by import By
import time
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service



# Cấu hình Selenium
options = webdriver.ChromeOptions()
# Đây là thư mục gốc chứa profile
options.add_argument("--user-data-dir=C:\\Users\\MINH\\AppData\\Local\\Google\\Chrome\\User Data")

# Chỉ định đúng profile (ở đây là Default)
options.add_argument("--profile-directory=Default")
options.add_argument("--disable-notifications")  # chặn popup notification
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

# Mở trang Facebook (cần login trước mới lấy được hết dữ liệu)
driver.get("https://m.facebook.com/tuoitredhthudaumot")
time.sleep(5)

# Scroll nhiều lần
SCROLL_PAUSE_TIME = 4
MAX_SCROLL = 10   # số lần scroll, bạn có thể tăng thêm

last_height = driver.execute_script("return document.body.scrollHeight")

for i in range(MAX_SCROLL):
    # Scroll xuống cuối
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
    time.sleep(SCROLL_PAUSE_TIME)

    # Kiểm tra xem có còn load thêm không
    new_height = driver.execute_script("return document.body.scrollHeight")
    if new_height == last_height:
        print("Hết bài post để load.")
        break
    last_height = new_height

# Lấy các bài viết sau khi scroll
posts = driver.find_elements(By.XPATH, '//div[@data-ad-preview="message"]')

print(f"Tổng số post lấy được: {len(posts)}")
for idx, p in enumerate(posts, 1):
    text = p.text.strip().replace("\n", " ")
    if text:
        print(f"{idx}. {text[:120]}...")  # in 120 ký tự đầu tiên

driver.quit()
