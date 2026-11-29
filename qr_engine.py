"""
SnapCode FX - QR Generation & Media Asset Engine
Dynamic template QR generation & deep links using Python QRCode & Pillow
"""

import io
import base64
import qrcode
from qrcode.image.styledpil import StyledPilImage
from qrcode.image.styles.moduledrawers import RoundedModuleDrawer
from qrcode.image.styles.colormasks import RadialGradiantColorMask

def generate_template_qr(data: str, border: int = 2, box_size: int = 8) -> str:
    """
    Generates a high-contrast QR code for instant CapCut / VN app preset deep links.
    Returns base64 encoded PNG image string.
    """
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=box_size,
        border=border,
    )
    qr.add_data(data)
    qr.make(fit=True)
    
    # Generate clean image
    img = qr.make_image(fill_color="#0b0e14", back_color="#ffffff")
    
    buffer = io.BytesIO()
    img.save(buffer, format="PNG")
    return base64.b64encode(buffer.getvalue()).decode("utf-8")

def generate_styled_qr(data: str, title: str = "SnapCode FX") -> str:
    """
    Generates a styled QR code representation for app deep-linking.
    """
    return generate_template_qr(data, border=3, box_size=9)
