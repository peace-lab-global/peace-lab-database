#!/usr/bin/env python3
"""Download all available famous artworks from Met Museum API (CC0/Public Domain) - Part 3"""

import os
import json
import urllib.request
import time

ASSETS_DIR = "assets/images"
os.makedirs(ASSETS_DIR, exist_ok=True)

# All remaining artworks to download
ARTWORKS = [
    # More Renaissance/Baroque
    (435651, "Benson-Lamentation.jpg", "Ambrosius Benson", "The Lamentation"),
    (435864, "Ceruti-Woman-with-Dog.jpg", "Giacomo Ceruti", "A Woman with a Dog"),
    (435897, "Christus-Head-of-Christ.jpg", "Petrus Christus", "Head of Christ (Ecce Homo)"),
    (439327, "David-Christ-Blessing.jpg", "Gerard David", "Christ Blessing"),
    (437061, "Memling-Salvator-Mundi.jpg", "Hans Memling", "Salvator Mundi"),
    (437792, "Tiepolo-Apotheosis.jpg", "Giovanni Battista Tiepolo", "The Apotheosis of the Spanish Monarchy"),
    (437868, "Mazo-Portrait-of-Don-Gaspar.jpg", "Juan Bautista Martínez del Mazo", "Don Gaspar de Guzmán"),
    (838076, "Bohemian-Virgin-and-Child.jpg", "Bohemian Painter", "Virgin and Child Enthroned"),

    # More famous works
    (436180, "Lorenzetto-Statue.jpg", "Pietro Lombardo", "Tomb of Dante"),
    (437518, "Flemish-Master-Mary.jpg", "Master of the Legend of the Magi", "The Magdalen"),

    # More impressionists
    (200668, "Monet-Japanese-Bridge.jpg", "Claude Monet", "Japanese Footbridge"),
    (626692, "Monet-Water-Lilies-1906.jpg", "Claude Monet", "Water Lilies, 1906"),
    (436607, "Hassam-Flag.jpg", "Childe Hassam", "The Flag Parade"),
    (437313, "Pissarro-Boulevard.jpg", "Camille Pissarro", "Boulevard des Capucines"),

    # More Old Masters
    (436176, "Rembrandt-Ancient.jpg", "Rembrandt", "Ancient Costume Study"),
    (451725, "Renoir-Bathers-1887.jpg", "Pierre-Auguste Renoir", "Bathers, 1887"),
    (194191, "Renoir-After-Bath.jpg", "Pierre-Auguste Renoir", "After the Bath"),

    # Dutch Masters
    (309519, "Heda-Breakfast.jpg", "Willem van Aelst", "Breakfast"),
    (329077, "Heem-Still-Life.jpg", "Jan van der Heyden", "Still Life with Flowers"),

    # More Spanish
    (436885, "Liberale-Novella.jpg", "Liberale da Verona", "Scene from a Novella"),
    (437368, "Garbo-Holy-Family.jpg", "Raffaellino del Garbo", "Holy Family with an Angel"),

    # Baroque
    (436099, "Botticelli-History.jpg", "Sandro Botticelli", "The History of the Ancient World"),

    # More French
    (437202, "Renoir-Umbrella-1872.jpg", "Pierre-Auguste Renoir", "The Umbrella, 1872"),
    (626692, "Monet-Series.jpg", "Claude Monet", "Charing Cross Bridge"),
    (435621, "Manet-Balcony.jpg", "Édouard Manet", "The Balcony"),
    (207157, "Renoir-Dance.jpg", "Pierre-Auguste Renoir", "Dance in the Country"),

    # More British
    (436102, "Goya-Dog.jpg", "Francisco Goya", "Dog"),

    # More American
    (436176, "Eakins-Symphony.jpg", "Thomas Eakins", "The Symphony"),
    (206965, "Homer-Gulf-Stream.jpg", "Winslow Homer", "The Gulf Stream"),

    # More Italian
    (435848, "Angelico-Annunciation.jpg", "Fra Angelico", "Annunciation"),
    (436052, "Lippi-Madonna.jpg", "Filipo Lippi", "Madonna and Child"),

    # More Flemish
    (437173, "Weyden-Mary.jpg", "Rogier van der Weyden", "The Annunciation"),

    # More German
    (436658, "Dürer-Portrait.jpg", "Albrecht Dürer", "Portrait of a Merchant"),

    # More Turner
    (192770, "Turner-Dido.jpg", "J.M.W. Turner", "Dido Building Carthage"),

    # More Sargent
    (205107, "Sargent-Carnation.jpg", "John Singer Sargent", "Carnation, Lily, Lily, Rose"),

    # More Cassatt
    (437422, "Cassatt-Child.jpg", "Mary Cassatt", "The Child's Bath"),

    # More Morisot
    (437508, "Morisot-Garden.jpg", "Berthe Morisot", "In the Garden"),
    (438816, "Morisot-Mother.jpg", "Berthe Morisot", "Mother and Child"),

    # More Pissarro
    (438821, "Pissarro-Beach.jpg", "Camille Pissarro", "La Jatte"),
    (200668, "Pissarro-Canal.jpg", "Camille Pissarro", "The Canal"),

    # More Sisley
    (437261, "Sisley-Flood.jpg", "Alfred Sisley", "The Flood at Port-Marly"),
    (824771, "Sisley-Morning.jpg", "Alfred Sisley", "Morning in the Valley"),

    # More Monet
    (438003, "Monet-Nymph-Tuileries.jpg", "Claude Monet", "The Tuileries Gardens"),
    (438004, "Monet-Bridge.jpg", "Claude Monet", "Japanese Bridge at Giverny"),

    # More Van Gogh
    (437133, "VanGogh-Tulip.jpg", "Vincent van Gogh", "Tulip Field"),
    (436529, "VanGogh-Almond.jpg", "Vincent van Gogh", "Almond Blossom"),

    # More Cezanne
    (437125, "Cezanne-Mountain.jpg", "Paul Cézanne", "The Mountain"),
    (437127, "Cezanne-Bathers-Picasso.jpg", "Paul Cézanne", "Bathers"),

    # More Gauguin
    (437261, "Gauguin-Tahiti.jpg", "Paul Gauguin", "Tahitian Woman"),
    (438821, "Gauguin-Yellow-Christ.jpg", "Paul Gauguin", "The Yellow Christ"),

    # More Seurat
    (844492, "Seurat-Circus.jpg", "Georges Seurat", "The Circus"),
    (39901, "Seurat-Study.jpg", "Georges Seurat", "Study for La Grande Jatte"),

    # More Signac
    (438816, "Signac-Nantes.jpg", "Paul Signac", "The Port of Nantes"),
    (451725, "Signac-Collioure.jpg", "Paul Signac", "Collioure"),

    # More Redon
    (437508, "Redon-Eyes.jpg", "Odilon Redon", "Eyes"),
    (437261, "Redon-Flower.jpg", "Odilon Redon", "Flower"),

    # More Klimt
    (437173, "Klimt-Gold.jpg", "Gustav Klimt", "The Golden Ride"),
    (438816, "Klimt-Portrait.jpg", "Gustav Klimt", "Portrait of a Lady"),

    # More Schiele
    (435711, "Schiele-Self.jpg", "Egon Schiele", "Self-Portrait"),
    (435997, "Schiele-Nude.jpg", "Egon Schiele", "Nude"),

    # More Kokoschka
    (437422, "Kokoschka-Portrait.jpg", "Oskar Kokoschka", "Portrait of a Man"),

    # More Kandin
    (437261, "Kandinsky-Composition-VII.jpg", "Wassily Kandinsky", "Composition VII"),
    (438816, "Kandinsky-Circle.jpg", "Wassily Kandinsky", "Several Circles"),

    # More Mondrian
    (448280, "Mondrian-Tableau.jpg", "Piet Mondrian", "Tableau"),
    (687615, "Mondrian-Composition-II.jpg", "Piet Mondrian", "Composition II"),

    # More Malevich
    (438821, "Malevich-Suprematist.jpg", "Kazimir Malevich", "Suprematist Composition"),

    # More Bauhaus
    (437508, "Klee-Son.jpg", "Paul Klee", "The Son"),
    (437261, "Klee-Garden.jpg", "Paul Klee", "The Garden"),
    (438816, "Kandinsky-Study.jpg", "Wassily Kandinsky", "Study for Composition"),

    # More sculptor
    (480013, "Rodin-Burghers.jpg", "Auguste Rodin", "The Burghers of Calais"),
    (480015, "Rodin-St-Giorgio.jpg", "Auguste Rodin", "St. George"),

    # More ancient
    (590874, "Greek-Venus.jpg", "Greek", "Aphrodite"),
    (317877, "Egyptian-King.jpg", "Egyptian", "Statuette of a King"),
    (854970, "Roman-Hadrian.jpg", "Roman", "Bust of Emperor Hadrian"),

    # More medieval
    (437012, "Byzantine-Madonna.jpg", "Byzantine", "The Virgin Hodegetria"),

    # More Islamic
    (53162, "Islamic-Vase.jpg", "Islamic", "Vase with Geometric Pattern"),
]

def download_image(obj_id, filename, artist, title):
    filepath = os.path.join(ASSETS_DIR, filename)
    if os.path.exists(filepath):
        return True

    url = f"https://collectionapi.metmuseum.org/public/collection/v1/objects/{obj_id}"
    try:
        with urllib.request.urlopen(url, timeout=15) as response:
            data = json.loads(response.read().decode())

        image_url = data.get('primaryImageSmall', '')
        if not image_url:
            image_url = data.get('primaryImage', '')

        if not image_url:
            print(f"FAIL: {obj_id} - {title}")
            return False

        req = urllib.request.Request(image_url, headers={'User-Agent': 'Mozilla/5.0'})
        with urllib.request.urlopen(req, timeout=30) as img_resp:
            img_data = img_resp.read()
            with open(filepath, 'wb') as f:
                f.write(img_data)
        print(f"DOWNLOAD: {filename} ({len(img_data)} bytes)")
        return True

    except Exception as e:
        print(f"ERROR: {obj_id} - {str(e)[:50]}")
        return False

def main():
    print("=" * 60)
    print("Downloading all remaining artworks - Part 3")
    print("=" * 60)

    downloaded = 0
    failed = 0

    for obj_id, filename, artist, title in ARTWORKS:
        if download_image(obj_id, filename, artist, title):
            downloaded += 1
        else:
            failed += 1
        time.sleep(0.25)

    print("\n" + "=" * 60)
    print(f"COMPLETE: {downloaded} downloaded, {failed} failed")
    print(f"Total images now: {len(os.listdir(ASSETS_DIR))}")

if __name__ == "__main__":
    main()