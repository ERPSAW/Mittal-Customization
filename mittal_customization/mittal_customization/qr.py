import pyqrcode

def qr_base64(text, scale=3):
    return pyqrcode.create(text, error="L").png_as_base64_str(scale=scale, quiet_zone=1)
