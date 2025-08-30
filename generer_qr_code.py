import qrcode
from PIL import Image

# URL de votre site 
url_site = "https://github.com/"

# Paramètres du QR code
# Version: taille du QR code (1-40). Plus le chiffre est grand, plus il peut contenir de données.
# Error_correction: niveau de correction d'erreur. H est le plus élevé.
# Box_size: nombre de pixels par "boîte" du QR code.
# Border: épaisseur de la bordure blanche autour du QR code.
qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

# Ajoute l'URL au QR code
qr.add_data(url_site)
qr.make(fit=True)

# Crée une image à partir du QR code
img = qr.make_image(fill_color="black", back_color="white")

# Sauvegarde l'image en tant que fichier PNG
img.save("mon_qr_code.png")

print("Le code QR a été généré et sauvegardé sous le nom 'mon_qr_code.png'")