import os
import urllib.request
import time
from duckduckgo_search import DDGS

def download_image(query, filename):
    print(f"Searching for: {query}")
    results = DDGS().images(keywords=query, max_results=10)
    
    for res in results:
        url = res.get('image')
        if url and (url.endswith('.jpg') or url.endswith('.png') or url.endswith('.jpeg')):
            try:
                print(f"Downloading {url} to {filename}...")
                req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
                with urllib.request.urlopen(req, timeout=10) as response, open(filename, 'wb') as out_file:
                    out_file.write(response.read())
                
                # Check if file is reasonably sized (not a 1kb error page)
                if os.path.getsize(filename) > 20000:
                    print(f"Success: {filename}")
                    return True
            except Exception as e:
                print(f"Failed to download {url}: {e}")
    print(f"Failed to find a suitable image for {query}")
    return False

def setup_assets():
    os.makedirs('assets/images', exist_ok=True)
    
    queries = {
        'hero.jpg': 'premium hair salon interior warm lighting',
        'hair.jpg': 'indian woman getting haircut at salon',
        'skin.jpg': 'indian woman facial treatment spa',
        'beauty.jpg': 'indian woman getting manicure salon',
        'bridal.jpg': 'authentic south indian bridal makeup',
        'men.jpg': 'indian men beard grooming barber shop',
        'trans1.jpg': 'beautiful balayage hair color salon',
        'trans2.jpg': 'gorgeous indian bridal makeup close up',
        'ig1.jpg': 'hair salon tools scissors',
        'ig2.jpg': 'salon hair styling products',
        'ig3.jpg': 'threading beauty service close up',
        'ig4.jpg': 'luxury spa interior warm',
        'ig5.jpg': 'hair stylist cutting hair close up'
    }

    for name, query in queries.items():
        path = os.path.join('assets/images', name)
        if not download_image(query, path):
            print(f"WARNING: Could not fetch {name}")
        time.sleep(1)

if __name__ == "__main__":
    setup_assets()
