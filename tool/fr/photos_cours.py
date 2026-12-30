"""Réduit les photos du cours et traduit leurs légendes.

    python3 photos_cours.py <50ohm-contents-dl> <police .otf>
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RACINE = Path(__file__).resolve().parents[2]
# Photo -> [(centre x, centre y, largeur effacée, texte[, taille])], sur l'original.
LEGENDES = {
    '11': [],
    '202': [(950, 290, 470, 'À bascule'), (1420, 475, 560, 'À glissière'),
            (1240, 1597, 430, 'Fermé'), (1155, 1832, 270, 'Ouvert')],
    '203': [],
    '204': [],
    '150': [],
    '172': [],
    '198': [],
    '286': [],
    '292': [],
    '205': [(787, 888, 200, 'CMS'), (975, 686, 200, 'Verte'),
            (1188, 533, 180, 'Jaune'), (1482, 238, 160, 'Rouge')],
    '206': [],
    '207': [],
    '208': [],
    '239': [],
    '262': [],
    '270': [],
    '271': [],
    '291': [],
    '332': [],
    '333': [],
    '88': [],
    '89': [],
    '90': [],
    '175': [],
    '176': [],
    '177': [],
    '209': [],
    '242': [],
    '243': [],
    '245': [],
    '246': [],
    '277': [],
    '294': [],
    '295': [(77, 234, 60, 'grillé', 17)],
    '296': [],
    '300': [],
    '306': [],
    '308': [],
    '334': [],
    '343': [],
    '171': [],
    '320': [],
    '335': [],
    '337': [],
    '351': [],
    '104': [],
    '109': [],
    '216': [],
    '193': [],
    '199': [],
    '326': [],
    '95': [],
    '135': [],
    '136': [],
    '68': [],
    '328': [],
    '63': [],
    '316': [],
    '332': [],
    '336': [],
    '65': [],
    '143': [],
    '144': [],
    '67': [],
    '73': [],
    '324': [],
    '325': [],
    '69': [],
    '70': [],
    '71': [],
    '74': [],
    '66': [(550, 168, 420, 'PE mousse', 64), (550, 245, 440, 'Blindage plein', 64),
           (1064, 751, 260, 'PE plein'), (2239, 522, 260, 'PE plein'),
           (2625, 1058, 260, 'PE plein'), (2492, 178, 370, 'Fiche PL')],
    '217': [],
    '331': [],
    '64': [],
    '75': [],
    '76': [],
    '82': [],
    '191': [],
    '244': [],
    '187': [],
    '196': [],
    '197': [],
    '212': [],
    '214': [],
    '215': [],
    '223': [],
    '224': [],
    '338': [],
    '340': [],
    '341': [],
}
# Hauteur gardée : la fiche technique en allemand est sous l'objet.
HAUTEURS = {'270': 325, '271': 235}


def main():
    police = ImageFont.truetype(sys.argv[2], 74)
    for numero, legendes in LEGENDES.items():
        source = Path(sys.argv[1]) / 'contents/photos' / f'{numero}.png'
        image = Image.open(source).convert('RGBA')
        fond = Image.new('RGBA', image.size, 'white')
        image = Image.alpha_composite(fond, image).convert('RGB')
        image = image.crop((0, 0, image.width, HAUTEURS.get(numero, image.height)))
        dessin = ImageDraw.Draw(image)
        for x, y, largeur, texte, *taille in legendes:
            haut = taille[0] * 46 // 74 if taille else 46
            gauche = x - largeur // 2
            fond = image.getpixel((gauche - 2, y)) if taille else 'white'
            dessin.rectangle((gauche, y - haut, x + largeur // 2, y + haut), fill=fond)
            dessin.text((x, y), texte, font=police.font_variant(size=taille[0])
                        if taille else police, fill='black', anchor='mm')
        image.thumbnail((900, 1000))
        image.save(RACINE / f'assets/cours/photo-{numero}.jpg', quality=82, optimize=True)


if __name__ == '__main__':
    main()
