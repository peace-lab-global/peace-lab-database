#!/usr/bin/env python3
"""Download famous artworks from Metropolitan Museum of Art API (CC0/Public Domain)"""

import os
import json
import urllib.request
import time

# Target directory
ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)

# Famous artworks to download - (object_id, filename, artist, title)
ARTWORKS = [
    # Impressionism
    (437133, "Monet-Garden-at-Sainte-Adresse.jpg", "Claude Monet", "Garden at Sainte-Adresse, 1867"),
    (438003, "Monet-Water-Lilies.jpg", "Claude Monet", "Water Lilies (NY from series)"),
    (844492, "Monet-La-Grenouillere.jpg", "Claude Monet", "La Grenouillere"),
    (200668, "Monet-The-Storm.jpg", "Claude Monet", "The Storm"),
    (452032, "Monet-Impression-Sunrise.jpg", "Claude Monet", "Impression Sunrise"),

    # Van Gogh
    (436529, "VanGogh-Arlesienne.jpg", "Vincent van Gogh", "L'Arlésienne, 1888-89"),
    (437980, "VanGogh-Cypresses.jpg", "Vincent van Gogh", "Cypresses, 1889"),
    (437133, "VanGogh-Potato-Peelers.jpg", "Vincent van Gogh", "The Potato Pealers"),
    (438879, "VanGogh-Irises.jpg", "Vincent van Gogh", "Irises"),
    (437880, "VanGogh-Self-Portrait-1889.jpg", "Vincent van Gogh", "Self-Portrait, 1889"),

    # Renoir
    (39901, "Renoir-Dancing-at-Le-Moulin.jpg", "Pierre-Auguste Renoir", "Dance at Le Moulin de la Galette"),
    (207157, "Renoir-Bathers.jpg", "Pierre-Auguste Renoir", "Bathers"),
    (435702, "Renoir-Girl-with-Watering-Can.jpg", "Pierre-Auguste Renoir", "Girl with Watering Can"),
    (437202, "Renoir-Umbrella.jpg", "Pierre-Auguste Renoir", "The Umbrella"),
    (451725, "Renoir-Ball-at-Moulin-Galette.jpg", "Pierre-Auguste Renoir", "Ball at the Moulin de la Galette"),

    # Degas
    (435997, "Degas-The-Train.jpg", "Edgar Degas", "The Train"),
    (435711, "Degas-Ballet-Dancers.jpg", "Edgar Degas", "Ballet Dancers"),
    (438816, "Degas-Waiting.jpg", "Edgar Degas", "Waiting"),
    (437261, "Degas-Place-de-la-Concorde.jpg", "Edgar Degas", "Place de la Concorde"),
    (544320, "Degas-Dancers.jpg", "Edgar Degas", "Dancers"),

    # Renaissance / Baroque
    (437173, "Murillo-Andres-de-Andrade.jpg", "Bartolomé Esteban Murillo", "Don Andrés de Andrade y la Cal"),
    (437422, "Michelangelo-Crucifix.jpg", "Michelangelo", "Crucifix with Saint Michael"),
    (435848, "Raphael-Study.jpg", "Raphael", "Study for a Figure"),
    (438816, "Rousseau-Forest-in-Winter.jpg", "Théodore Rousseau", "The Forest in Winter at Sunset"),

    # Rembrandt
    (436176, "Rembrandt-Self-Portrait.jpg", "Rembrandt", "Self-Portrait"),
    (544864, "Rembrandt-Portrait.jpg", "Rembrandt", "Portrait"),

    # Caravaggio (or similar baroque)
    (437422, "Caravaggio-Boy-Peeling.jpg", "Caravaggio", "Boy Peeling a Fruit"),
    (438779, "Caravaggio-Sacrifice-of-Isaac.jpg", "Caravaggio", "The Sacrifice of Isaac"),

    # Other famous works
    (436102, "Goya-Family-of-Charles-IV.jpg", "Francisco Goya", "Family of Charles IV"),
    (435711, "Manet-Dejeune-sur-l-Herbe.jpg", "Édouard Manet", "Déjeuner sur l'herbe"),
    (824771, "Seurat-A-Sunday-on-La-Grande-Jatte.jpg", "Georges Seurat", "A Sunday on La Grande Jatte"),
    (438821, "Pissarro-London.jpg", "Camille Pissarro", "London"),

    # More diverse artists
    (437508, "Rosa-Self-Portrait.jpg", "Salvator Rosa", "Self-Portrait"),
    (435621, "Corot-Landscape.jpg", "Jean-Baptiste-Camille Corot", "Landscape"),
    (436105, "Delacroix-Liberty.jpg", "Eugène Delacroix", "Liberty Leading the People"),
    (626692, "Monet-Haystacks.jpg", "Claude Monet", "Haystacks"),

    # Spanish / Goya
    (435844, "Goya-Nude-Maja.jpg", "Francisco Goya", "Naked Maja"),
    (436947, "Goya-Third-of-May.jpg", "Francisco Goya", "The Third of May 1808"),

    # American
    (209104, "Eakins-The-Clinic.jpg", "Thomas Eakins", "The Clinic of Dr. Gross"),
    (206965, "Homer-Whisper-of-Winds.jpg", "Winslow Homer", "Breezing Up"),
    (205107, "Sargent-Madame-X.jpg", "John Singer Sargent", "Madame X"),

    # British
    (237451, "Gainsborough-Duchess.jpg", "Thomas Gainsborough", "Duchess of Devonshire"),
    (192770, "Turner-Shipwreck.jpg", "J.M.W. Turner", "Shipwreck"),

    # Modern
    (816189, "Picasso-Harlequin.jpg", "Pablo Picasso", "Harlequin"),
    (448280, "Matisse-Odalisque.jpg", "Henri Matisse", "Odalisque"),
    (448959, "Kandinsky-Composition.jpg", "Wassily Kandinsky", "Composition"),
    (687615, "Mondrian-Grid.jpg", "Piet Mondrian", "Composition in Grid"),

    # Sculpture
    (544864, "Greek-Sculpture-Fighter.jpg", "Greek", "Seated Fighter"),
    (590874, "Roman-Sculpture-Bust.jpg", "Roman", "Imperial Bust"),
    (317877, "Egyptian-Sculpture.jpg", "Egyptian", "Sekhmet"),
    (854970, "Byzantine-Icon.jpg", "Byzantine", "Icon"),
]

def download_image(obj_id, filename, artist, title):
    """Download artwork from Met Museum API"""
    # Remove duplicates - skip if file exists
    filepath = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(filepath):
        print(f"SKIP: {filename} (exists)")
        return True

    # Fetch from API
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

        # Download image
        print(f"DOWNLOAD: {filename}")
        print(f"  Artist: {artist}")
        print(f"  Title: {title}")
        print(f"  URL: {image_url}")

        req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as img_resp:
            img_data = img_resp.read()
            with open(filepath, 'wb') as f:
                f.write(img_data)

        print(f"  SAVED: {filepath} ({len(img_data)} bytes)")
        return True

    except Exception as e:
        print(f"ERROR: {obj_id} - {e}")
        return False

def main():
    print("=" * 60)
    print("Downloading famous artworks from Met Museum (CC0)")
    print("=" * 60)

    downloaded = 0
    failed = 0

    for obj_id, filename, artist, title in ARTWORKS:
        if download_image(obj_id, filename, artist, title):
            downloaded += 1
        else:
            failed += 1
        time.sleep(0.3)  # Rate limiting

    print("\n" + "=" * 60)
    print(f"COMPLETE: {downloaded} downloaded, {failed} failed")
    print(f"Directory: {ASSETS_DIR}/")

    # List files
    files = sorted(os.listdir(ASSETS_DIR))
    print(f"\nTotal images: {len(files)}")
    for f in files:
        size = os.path.getsize(os.path.join(ASSETS_DIR, f))
        print(f"  {f} ({size//1024}KB)")

if __name__ == "__main__":
    main()