from django.shortcuts import render

# Create your views here.

#==================================================
# View principal para gerar QR Codes no navegador
#==================================================

import base64
from io import BytesIO
from django.shortcuts import render
import qrcode


def inicio(req):
    # Variáveis para guardar o texto e a imagem em base64
    #----------------------------------------------------
    texto = ""
    img_b64 = ""

    if req.method == "POST":
        texto = req.POST.get("texto", "").strip()

        if texto:
            img = qrcode.make(texto)
            buf = BytesIO()
            img.save(buf, format="PNG")
            img_b64 = base64.b64encode(buf.getvalue()).decode("utf-8")

    ctx = {
        "texto": texto,
        "img_b64": img_b64,
    }
    return render(req, "index.html", ctx)
