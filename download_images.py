import os
import urllib.request
import time

items = {
    'm1_shirt.jpg': 'mens,shirt',
    'm2_pants.jpg': 'mens,pants',
    'm3_overcoat.jpg': 'mens,overcoat',
    'm4_blazer.jpg': 'mens,blazer',
    'w1_dress.jpg': 'womens,dress',
    'w2_sweater.jpg': 'womens,sweater',
    'w3_trousers.jpg': 'womens,trousers',
    'w4_blazer.jpg': 'womens,blazer',
    'k1_tee.jpg': 'kids,tshirt',
    'k2_overalls.jpg': 'kids,overalls',
    'k3_jacket.jpg': 'kids,jacket',
    'a1_bag.jpg': 'bag,leather',
    'a2_sunglasses.jpg': 'sunglasses',
    'a3_watch.jpg': 'watch'
}

os.makedirs('images', exist_ok=True)
print("Downloading high-quality stock images...")

for filename, tags in items.items():
    url = f"https://loremflickr.com/500/625/{tags}/all"
    filepath = os.path.join('images', filename)
    print(f"Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filepath)
    except Exception as e:
        print(f"Failed to download {filename}: {e}")
    time.sleep(0.5) # Politeness delay

print("All downloads complete!")
