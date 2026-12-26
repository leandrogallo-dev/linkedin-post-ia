"""Dibuja la infografía en varios diseños y formatos con Pillow."""
from io import BytesIO

from matplotlib import font_manager, mathtext
from matplotlib.font_manager import FontProperties
from PIL import Image, ImageDraw, ImageFont

from estilos import ESTILOS

ANCHO, M = 1080, 56
FORMATOS = {"vertical": 1350, "cuadrado": 1080, "historia": 1920}
ENCABEZADOS = ["izquierda", "centrado", "banda"]


def fuente(tam, negrita=False):
    prop = FontProperties(family="DejaVu Sans", weight="bold" if negrita else "normal")
    return ImageFont.truetype(font_manager.findfont(prop), tam)


def partir(d, texto, f, ancho):
    lineas, actual = [], ""
    for palabra in texto.split():
        prueba = f"{actual} {palabra}".strip()
        if d.textlength(prueba, font=f) <= ancho or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = palabra
    return lineas + [actual]


def bloque(d, texto, x, y, ancho, alto, tam, color, negrita=False, centrado=False):
    """Escribe texto ajustando el tamaño para que entre en la caja. Devuelve la y final."""
    while True:
        f = fuente(tam, negrita)
        lineas = partir(d, texto, f, ancho)
        entra = len(lineas) * tam * 1.3 <= alto and all(
            d.textlength(l, font=f) <= ancho for l in lineas)
        if entra or tam <= 14:
            break
        tam -= 2
    for l in lineas:
        d.text((x + (ancho - d.textlength(l, font=f)) / 2 if centrado else x, y), l,
               font=f, fill=color)
        y += tam * 1.3
    return y


def formula_png(latex, color):
    """Convierte una fórmula LaTeX (mathtext) en una imagen transparente."""
    buf = BytesIO()
    mathtext.math_to_image(latex, buf, prop=FontProperties(size=22), dpi=200, format="png")
    gris = Image.open(buf).convert("L")
    img = Image.new("RGBA", gris.size, color)
    img.putalpha(gris.point(lambda p: 255 - p))
    return img


def numero(d, x, y, n, color, r=30):
    d.ellipse((x, y, x + 2 * r, y + 2 * r), fill=color)
    d.text((x + r, y + r), str(n), font=fuente(r, True), fill="white", anchor="mm")


def ficha(d, t, x, y, w, h, color_titulo, color_texto):
    """Título y texto apilados dentro de una caja."""
    fin = bloque(d, t.titulo, x, y, w, min(72, h * 0.4), 30, color_titulo, True)
    bloque(d, t.texto, x, fin + 8, w, y + h - fin - 8, 28, color_texto)


def lista(d, ts, e, top, bot):
    h = (bot - top - 48) // 4
    for i, t in enumerate(ts):
        y, c = top + i * (h + 16), e["acentos"][i]
        d.rounded_rectangle((M, y, ANCHO - M, y + h), 18, fill=e["panel"])
        d.rectangle((M, y + 16, M + 12, y + h - 16), fill=c)
        numero(d, M + 30, y + h // 2 - 30, i + 1, c)
        ficha(d, t, M + 112, y + 10, 830, h - 16, c, e["texto"])


def grilla(d, ts, e, top, bot):
    w, h = (ANCHO - 2 * M - 20) // 2, (bot - top - 20) // 2
    for i, t in enumerate(ts):
        x, y, c = M + i % 2 * (w + 20), top + i // 2 * (h + 20), e["acentos"][i]
        d.rounded_rectangle((x, y, x + w, y + h), 28, fill=e["panel"])
        numero(d, x + 20, y + 16, i + 1, c, 24)
        ficha(d, t, x + 20, y + 76, w - 40, h - 86, c, e["texto"])


def camino(d, ts, e, top, bot):
    h = (bot - top) // 4
    d.line((M + 30, top + 30, M + 30, top + 3 * h + 30), fill=e["suave"], width=5)
    for i, t in enumerate(ts):
        y = top + i * h
        numero(d, M, y, i + 1, e["acentos"][i])
        ficha(d, t, M + 92, y, 876, h - 8, e["titulo"], e["suave"])


def zigzag(d, ts, e, top, bot):
    h = (bot - top - 48) // 4
    for i, t in enumerate(ts):
        y, x, c = top + i * (h + 16), M + (i % 2) * 130, e["acentos"][i]
        d.rounded_rectangle((x, y, x + 838, y + h), h // 3, fill=e["panel"], outline=c, width=5)
        numero(d, x + 24, y + h // 2 - 30, i + 1, c)
        ficha(d, t, x + 108, y + 10, 690, h - 16, c, e["texto"])


def bandas(d, ts, e, top, bot):
    h = (bot - top) // 4
    for i, t in enumerate(ts):
        y = top + i * h
        d.rectangle((0, y, ANCHO, y + h), fill=e["acentos"][i])
        d.text((M, y + h // 2), f"0{i + 1}", font=fuente(56, True), fill="white", anchor="lm")
        ficha(d, t, M + 120, y + 10, 848, h - 16, "white", "white")


def revista(d, ts, e, top, bot):
    w, h = (ANCHO - 2 * M - 48) // 2, (bot - top) // 2
    for i, t in enumerate(ts):
        x, y = M + i % 2 * (w + 48), top + i // 2 * h
        d.line((x, y, x + w, y), fill=e["borde"], width=6)
        d.text((x, y + 14), str(i + 1), font=fuente(64, True), fill=e["suave"])
        ficha(d, t, x, y + 96, w, h - 108, e["titulo"], e["suave"])


def terminal(d, ts, e, top, bot):
    d.rounded_rectangle((M, top, ANCHO - M, bot), 24, fill="#0D1117", outline="#30363D", width=3)
    for i, c in enumerate(["#FF5F56", "#FFBD2E", "#27C93F"]):
        d.ellipse((M + 24 + i * 34, top + 18, M + 44 + i * 34, top + 38), fill=c)
    h = (bot - top - 60) // 4
    for i, t in enumerate(ts):
        y, c = top + 56 + i * h, ["#7EE787", "#79C0FF", "#D2A8FF", "#FFA657"][i]
        d.text((M + 28, y), ">>>", font=fuente(26, True), fill=c)
        ficha(d, t, M + 100, y, 830, h - 8, c, "#E6EDF3")


def mosaico(d, ts, e, top, bot):
    w, h = ANCHO // 2, (bot - top) // 2
    for i, t in enumerate(ts):
        x, y = i % 2 * w, top + i // 2 * h
        d.rectangle((x, y, x + w, y + h), fill=e["acentos"][i])
        ficha(d, t, x + 36, y + 22, w - 72, h - 32, "white", "white")


def escalera(d, ts, e, top, bot):
    h = (bot - top - 36) // 4
    for i, t in enumerate(ts):
        x, y = M + i * 62, top + i * (h + 12)
        d.rounded_rectangle((x, y, x + 782, y + h), 12, fill=e["panel"])
        d.rectangle((x, y, x + 76, y + h), fill=e["acentos"][i])
        d.text((x + 38, y + h // 2), str(i + 1), font=fuente(36, True), fill="white", anchor="mm")
        ficha(d, t, x + 96, y + 8, 668, h - 12, e["acentos"][i], e["texto"])


def tabla(d, ts, e, top, bot):
    h = (bot - top) // 4
    d.rectangle((M, top, ANCHO - M, top + 4 * h), fill=e["panel"])
    for i, t in enumerate(ts):
        y = top + i * h
        d.rectangle((M, y, M + 300, y + h), fill=e["acentos"][i])
        bloque(d, t.titulo, M + 20, y + 20, 260, h - 30, 32, "white", True)
        bloque(d, t.texto, M + 324, y + 20, 620, h - 30, 28, e["texto"])
        d.line((M, y, ANCHO - M, y), fill=e["suave"], width=2)


def chat(d, ts, e, top, bot):
    h = (bot - top - 48) // 4
    for i, t in enumerate(ts):
        y, der = top + i * (h + 16), i % 2
        x = M + 140 if der else M
        fondo = e["acentos"][i] if der else e["panel"]
        d.rounded_rectangle((x, y, x + 828, y + h), 36, fill=fondo)
        pico = x + 828 if der else x
        d.polygon([(pico, y + h - 44), (pico + (24 if der else -24), y + h), (pico, y + h - 8)],
                  fill=fondo)
        ficha(d, t, x + 30, y + 10, 768, h - 16,
              "white" if der else e["acentos"][i], "white" if der else e["texto"])


def carpeta(d, ts, e, top, bot):
    h = (bot - top) // 4
    for i, t in enumerate(ts):
        y, x, c = top + i * h, M + i * 230, e["acentos"][i]
        d.rounded_rectangle((x, y, x + 270, y + 50), 14, fill=c)
        d.text((x + 135, y + 20), f"Idea {i + 1}", font=fuente(24, True), fill="white", anchor="mm")
        d.rectangle((M, y + 38, ANCHO - M, y + h - 8), fill=e["panel"], outline=c, width=5)
        ficha(d, t, M + 24, y + 46, 920, h - 58, c, e["texto"])


def notas(d, ts, e, top, bot):
    w, h = (ANCHO - 2 * M - 40) // 2, (bot - top - 50) // 2
    for i, (t, papel) in enumerate(zip(ts, ["#FFF3A3", "#BDF0D0", "#CBE4FF", "#FFD3E2"])):
        x, y = M + i % 2 * (w + 40), top + 16 + i // 2 * (h + 34)
        d.rectangle((x + 10, y + 10, x + w + 10, y + h + 10), fill="#00000055")
        d.rectangle((x, y, x + w, y + h), fill=papel)
        d.rectangle((x + w // 2 - 60, y - 14, x + w // 2 + 60, y + 16), fill="#C9C2AE")
        ficha(d, t, x + 24, y + 32, w - 48, h - 42, "#1F2937", "#1F2937")


def cuaderno(d, ts, e, top, bot):
    d.rectangle((M, top, ANCHO - M, bot), fill="#FFFDF5")
    for y in range(top + 44, bot, 44):
        d.line((M, y, ANCHO - M, y), fill="#BFD7F2", width=2)
    d.line((M + 90, top, M + 90, bot), fill="#E5737A", width=3)
    h = (bot - top) // 4
    for i, t in enumerate(ts):
        y = top + i * h + 12
        numero(d, M + 18, y, i + 1, e["acentos"][i], 27)
        ficha(d, t, M + 114, y, 830, h - 18, e["acentos"][i], "#1F2937")


DISENOS = {f.__name__: f for f in
           (lista, grilla, camino, zigzag, bandas, revista, terminal,
            mosaico, escalera, tabla, chat, carpeta, notas, cuaderno)}


def crear_imagen(post, ruta, formula=None, autor="", estilo="noche", diseno="lista",
                 formato="vertical", encabezado="izquierda"):
    e, alto = ESTILOS[estilo], FORMATOS[formato]
    img = Image.new("RGB", (ANCHO, alto), e["fondo"])
    d = ImageDraw.Draw(img)
    ancho = ANCHO - 2 * M

    color, sub = e["titulo"], e["suave"]
    if encabezado == "banda":
        d.rectangle((0, 0, ANCHO, 270), fill=e["acentos"][0])
        color = sub = "white"
    centro = encabezado == "centrado"
    y = bloque(d, post.titulo, M, 40, ancho, 140, 56, color, True, centro)
    bloque(d, post.subtitulo, M, y + 10, ancho, 70, 28, sub, centrado=centro)

    pie = alto - 180  # inicio de la conclusión
    fin = pie - (150 if formula else 20)
    DISENOS[diseno](d, post.tarjetas, e, 290, fin)

    if formula:
        d.rounded_rectangle((M, fin + 16, ANCHO - M, pie - 16), 18, fill=e["panel"],
                            outline=e["acentos"][0], width=3)
        f = formula_png(formula, e["texto"])
        f.thumbnail((ancho - 60, 100))
        img.paste(f, ((ANCHO - f.width) // 2, (fin + pie - f.height) // 2), f)

    d.rounded_rectangle((M, pie, ANCHO - M, pie + 126), 18, outline=e["borde"], width=4)
    bloque(d, post.conclusion, M + 24, pie + 18, ancho - 48, 100, 30, e["titulo"], True, True)
    if autor:
        d.text((ANCHO - M, alto - 26), autor, font=fuente(22), fill=e["suave"], anchor="rm")
    img.save(ruta, format="PNG")
