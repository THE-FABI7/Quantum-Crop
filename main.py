# ...existing code...
import os
import qrcode

def generar_qr(url: str, salida: str = "quantum_crop_qr.png"):
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(salida)
    return salida

if __name__ == "__main__":
    url = "https://quantum-crop.netlify.app/"
    fichero = generar_qr(url)
    print(f"QR guardado en: {fichero}")
    # En Windows abrir la imagen automáticamente
    try:
        os.startfile(fichero)
    except Exception:
        pass
