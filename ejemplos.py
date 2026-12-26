"""Genera ejemplos_disenos.png y ejemplos_estilos.png (no usa Ollama)."""
from io import BytesIO

from PIL import Image, ImageDraw

from estilos import ESTILOS
from generador import Post
from imagen import DISENOS, ENCABEZADOS, crear_imagen, fuente
from temas import TEMAS

TEXTO = "Actualiza la probabilidad de una hipótesis con nueva evidencia, que puede subirla o bajarla."
POST = Post(
    titulo="Teorema de Bayes", subtitulo="La ciencia de actualizar creencias con datos.",
    tarjetas=[{"titulo": t, "texto": TEXTO} for t in
              ["Evidencia", "Independencia condicional", "Probabilidad previa", "Aplicaciones"]],
    conclusion="La evidencia puede aumentar o disminuir la probabilidad.",
    descripcion="x" * 160, hashtags=["a", "b", "c"])


def lamina(casos, columnas, ruta):
    w, h = 432, 540
    filas = -(-len(casos) // columnas)
    hoja = Image.new("RGB", (columnas * (w + 16) + 16, filas * (h + 56) + 16), "#777C85")
    d = ImageDraw.Draw(hoja)
    for i, (nombre, opciones) in enumerate(casos):
        buf = BytesIO()
        buf.name = "x.png"
        crear_imagen(POST, buf, TEMAS["bayes"]["formula"], "Tu Nombre", **opciones)
        x, y = 16 + i % columnas * (w + 16), 16 + i // columnas * (h + 56)
        hoja.paste(Image.open(buf).resize((w, h)), (x, y))
        d.text((x + w // 2, y + h + 22), nombre, font=fuente(28, True), fill="white", anchor="mm")
    hoja.save(ruta)


if __name__ == "__main__":
    paletas, disenos = list(ESTILOS), list(DISENOS)
    claves = ["noche", "coral", "grafito", "menta", "vino", "cielo", "papel"]
    lamina([(n, {"diseno": n, "estilo": (claves + paletas[12:])[i],
                 "encabezado": ENCABEZADOS[i % 3]}) for i, n in enumerate(disenos)],
           5, "ejemplos_disenos.png")
    lamina([(f"{n} / {disenos[i % len(disenos)]}",
             {"estilo": n, "diseno": disenos[i % len(disenos)],
              "encabezado": ENCABEZADOS[(i + 1) % 3]}) for i, n in enumerate(paletas)],
           6, "ejemplos_estilos.png")
