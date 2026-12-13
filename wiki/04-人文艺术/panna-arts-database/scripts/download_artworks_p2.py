#!/usr/bin/env python3
"""Download famous artworks from Met Museum API (CC0/Public Domain) - Part 2"""

import os
import json
import urllib.request
import time

ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)

# Additional artworks found via search
ARTWORKS = [
    # Cezanne
    (435882, "Cezanne-Still-Life-Apples.jpg", "Paul Cézanne", "Still Life with Apples and a Pot of Primroses, ca. 1890"),

    # Van Gogh additional
    (436527, "VanGogh-Flowering-Orchard.jpg", "Vincent van Gogh", "The Flowering Orchard, 1888"),

    # More diverse: Chinese and Japanese art
    (437878, "Chinese-Painting-Landscape.jpg", "Chinese", "Chinese Painting"),
    (437880, "Young-Woman-with-a-Lute.jpg", "Johannes Vermeer", "Young Woman with a Lutem ca. 1662-63"),

    # More impressionist works
    (437135, "Monet-Rouen-Cathedral.jpg", "Claude Monet", "Rouen Cathedral series"),
    (437127, "Monet-Poppies.jpg", "Claude Monet", "Poppies at Argenteuil"),
    (437125, "Monet-Garden.jpg", "Claude Monet", "Garden"),
    (437122, "Monet-Nymph.jpg", "Claude Monet", "Nymph in the Garden"),

    # Baroque and Renaissance
    (437457, "Raphael-St-Catherine.jpg", "Raphael", "Saint Catherine of Alexandria"),
    (436099, "Botticelli-Teaching.jpg", "Sandro Botticelli", "Teaching"),
    (436176, "Rembrandt-Man-in-Oriental.jpg", "Rembrandt", "Man in Oriental Costume"),
    (436658, "Holbein-Hermann-von-Wedigh.jpg", "Hans Holbein the Younger", "Hermann von Wedigh III"),

    # Fragonard - famous works
    (435997, "Fragonard-The-Swing.jpg", "Jean-Honoré Fragonard", "The Swing, 1767"),

    # More American art
    (454313, "Eakins-The-Swimmers.jpg", "Thomas Eakins", "The Swimmers"),
    (437577, "Homer-Northwest-Winds.jpg", "Winslow Homer", "The Northwest Wind"),

    # Dutch Masters
    (436100, "Hals-Laughing.jpg", "Frans Hals", "Laughing Cavalier"),
    (437133, "Steen-Feast.jpg", "Jan Steen", "The Feast of St. Nicholas"),

    # Spanish Masters
    (435793, "Zurbaran-Still-Life.jpg", "Francisco de Zurbarán", "Still Life with Lemons"),

    # More modern
    (435621, "Manet-Railway.jpg", "Édouard Manet", "The Railway"),
    (437892, "Monet-Nymph-Tuileries.jpg", "Claude Monet", "Nymph of the Tuileries"),

    # Sculpture - Rodin
    (480013, "Rodin-Thinker.jpg", "Auguste Rodin", "The Thinker"),
    (480015, "Rodin-Gates-of-Hell.jpg", "Auguste Rodin", "The Gates of Hell"),

    # More Baroque
    (437422, "Caravaggio-Judith.jpg", "Caravaggio", "Judith Beheading Holofernes"),
    (437980, "Velazquez-Portrait.jpg", "Diego Velázquez", "Portrait"),

    # More Renaissance
    (437012, "Medieval-King-Queen.jpg", "Master of Lecceto", "King Solomon and the Queen of Sheba"),
    (435764, "Renaissance-Virgin-Child.jpg", "Hans Traut", "Virgin and Child"),

    # Turner
    (437132, "Turner-Fighting-Temeraire.jpg", "J.M.W. Turner", "The Fighting Temeraire"),

    # More French
    (435882, "Daumier-Don Quixote.jpg", "Honoré Daumier", "Don Quixote and Sancho Panza"),
    (436121, "Degas-Woman-Vase.jpg", "Edgar Degas", "Woman Seated beside a Vase of Flowers"),

    # British
    (437456, "Gainsborough-Lady.jpg", "Thomas Gainsborough", "Lady in Blue"),
    (237451, "Gainsborough-Duchess.jpg", "Thomas Gainsborough", "Duchess of Devonshire"),

    # German
    (436658, "Durer-Engraving.jpg", "Albrecht Dürer", "Master Engravings"),
    (436896, "Botticelli-Portrait.jpg", "Fra Filippo Lippi", "Portrait of a Woman"),
]

def download_image(obj_id, filename, artist, title):
    filepath = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(filepath):
        print(f"SKIP: {filename} (exists)")
        return True

    url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}"
    try:
        with urllib.request.urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode())

        image_url = data.get('primaryImageSmall', '')
        if not image_url:
            image_url = data.get('primaryImage', '')

        if not image_url:
            print(f"FAIL: {obj_id} - {title} (no image)")
            return False

        print(f"DOWNLOAD: {filename}")
        print(f"  {artist} - {title}")
        print(f"  URL: {image_url[:60]}...")

        req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as img_resp:
            img_data = img_resp.read()
            with open(filepath, 'wb') as f:
                f.write(img_data)
        print(f"  SAVED: ({len(img_data)} bytes)")
        return True

    except Exception as e:
        print(f"ERROR: {obj_id} - {e}")
        return False

def main():
    print("=" * 60)
    print("Downloading additional artworks - Part 2")
    print("=" * 60)

    downloaded = 0
    failed = 0

    for obj_id, filename, artist, title in ARTWORKS:
        if download_image(obj_id, filename, artist, title):
            downloaded += 1
        else:
            failed += 1
        time.sleep(0.3)

    print("\n" + "=" * 60)
    print(f"COMPLETE: {downloaded} downloaded, {failed} failed")
    print(f"Total images now: {len(os.listdir(ASSETS_DIR))}")

if __name__ == "__main__":
    main()