import os
import time
from selenium import webdriver

def take_screenshots():
    file_path = f"file:///{os.path.abspath('index.html').replace(chr(92), '/')}"
    
    try:
        from selenium.webdriver.edge.options import Options
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        driver = webdriver.Edge(options=options)
    except Exception:
        from selenium.webdriver.chrome.options import Options
        options = Options()
        options.add_argument("--headless")
        options.add_argument("--disable-gpu")
        driver = webdriver.Chrome(options=options)

    # Desktop screenshot
    driver.set_window_size(1440, 1080)
    driver.get(file_path)
    time.sleep(3)
    driver.save_screenshot("desktop_v4_screenshot.png")
    
    # Mobile screenshot
    driver.set_window_size(390, 844)
    driver.get(file_path)
    time.sleep(3)
    driver.save_screenshot("mobile_v4_screenshot.png")
    
    driver.quit()
    print("Screenshots saved.")

if __name__ == "__main__":
    take_screenshots()
