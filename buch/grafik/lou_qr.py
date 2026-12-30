"""Erzeugt den QR-Code zu Lou (schwarzweiß, hohe Fehlerkorrektur) als PNG."""
from pathlib import Path
import qrcode

LINK = "https://chatgpt.com/g/g-683c711092c88191bdf795ebb6b5db4d-bettermind-mit-lou-glow-up-fur-dein-leben"
qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=20, border=2)
qr.add_data(LINK)
qr.make(fit=True)
qr.make_image(fill_color="black", back_color="white").save(Path(__file__).with_name("lou_qr.png"))
