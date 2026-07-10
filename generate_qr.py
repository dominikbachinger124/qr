import qrcode

markdown_text = """# Erdbeereis

## Kategorie

Rezept / Eis / Dessert

## Zutaten

| Zutat | Menge | Funktion |
|---|---:|---|
| Frische Sahne, mind. 30 % Fett | 350 ml | Cremigkeit, Fettgehalt fürs Mundgefühl |
| Vollmilch | 150 ml | Basis für die Crème anglaise |
| Kondensierte Magermilch, ungesüßt | 100 g | Bindet Wasser, sorgt für Cremigkeit |
| Eigelb | 4 Stück, ca. 70-80 g | Emulgator, verhindert Eiskristalle |
| Zucker | 100-120 g | Süße, senkt den Gefrierpunkt |
| Frische Erdbeeren | 250 g | Geschmacksträger |

## Notizen

- Erdbeeren vorher pürieren.
- Masse gut kühlen.
- Danach in der Eismaschine gefrieren lassen.
"""

# QR-Code mit erweiterten Optionen erstellen
qr = qrcode.QRCode(
    version=None,
    error_correction=qrcode.constants.ERROR_CORRECT_M,
    box_size=10,
    border=4,
)

qr.add_data(markdown_text)
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("erdbeereis_markdown_qr.png")
print("QR-Code wurde als erdbeereis_markdown_qr.png gespeichert.")

# Markdown-Datei erstellen
with open("erdbeereis.md", "w", encoding="utf-8") as f:
    f.write(markdown_text)
print("Markdown-Datei wurde erstellt: erdbeereis.md")
