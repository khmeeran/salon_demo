import os
import urllib.request
import time
from selenium import webdriver

def setup_assets():
    os.makedirs('assets/images', exist_ok=True)
    
    # A robust list of images. If one fails, we fall back to a reliable one.
    base_images = {
        'hero.jpg': 'https://images.unsplash.com/photo-1521590832167-7bfc17484d20?auto=format&fit=crop&w=1920&q=80', # Warm salon interior
        'hair.jpg': 'https://images.unsplash.com/photo-1595476108010-b4d1f10d5e6b?auto=format&fit=crop&w=800&q=80', # Hair
        'skin.jpg': 'https://images.unsplash.com/photo-1616394584738-fc6e612e71b9?auto=format&fit=crop&w=800&q=80', # Spa/Facial
        'beauty.jpg': 'https://images.unsplash.com/photo-1515377905703-c4788e51af15?auto=format&fit=crop&w=800&q=80', # Makeup/Beauty
        'bridal.jpg': 'https://images.unsplash.com/photo-1583391733958-d25d19455c1d?auto=format&fit=crop&w=1200&q=80', # South Asian woman / Bridal feel
        'men.jpg': 'https://images.unsplash.com/photo-1622286342621-4bd786c2447c?auto=format&fit=crop&w=800&q=80', # Men grooming
        'trans1.jpg': 'https://images.unsplash.com/photo-1562322140-8baeececf3df?auto=format&fit=crop&w=600&q=80',
        'trans2.jpg': 'https://images.unsplash.com/photo-1522337660859-02fbefca4702?auto=format&fit=crop&w=600&q=80',
        'ig1.jpg': 'https://images.unsplash.com/photo-1560066984-138dadb4c035?auto=format&fit=crop&w=400&h=400&q=80',
        'ig2.jpg': 'https://images.unsplash.com/photo-1516975080665-220020666710?auto=format&fit=crop&w=400&h=400&q=80',
        'ig3.jpg': 'https://images.unsplash.com/photo-1570172619644-defd7590815a?auto=format&fit=crop&w=400&h=400&q=80',
        'ig4.jpg': 'https://images.unsplash.com/photo-1522337360788-8b13dee7a37e?auto=format&fit=crop&w=400&h=400&q=80',
        'ig5.jpg': 'https://images.unsplash.com/photo-1580618672591-408332152ee9?auto=format&fit=crop&w=400&h=400&q=80'
    }

    fallback_url = 'https://images.unsplash.com/photo-1560066984-138dadb4c035?auto=format&fit=crop&w=800&q=80'

    for name, url in base_images.items():
        path = os.path.join('assets/images', name)
        if not os.path.exists(path):
            print(f"Downloading {name}...")
            try:
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req) as response, open(path, 'wb') as out_file:
                    out_file.write(response.read())
            except Exception as e:
                print(f"Failed to download {name}: {e}. Using fallback.")
                try:
                    req = urllib.request.Request(fallback_url, headers={'User-Agent': 'Mozilla/5.0'})
                    with urllib.request.urlopen(req) as response, open(path, 'wb') as out_file:
                        out_file.write(response.read())
                except:
                    pass # Ensure script continues
            time.sleep(0.5)
    print("Assets ready.")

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
    setup_assets()
    take_screenshots()
