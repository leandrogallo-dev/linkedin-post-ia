"""Uso: python main.py --tema sql --autor "Tu Nombre" """
import argparse
import random
import re
from datetime import datetime
from pathlib import Path

from generador import Post, generar
from estilos import ESTILOS
from imagen import DISENOS, ENCABEZADOS, FORMATOS, crear_imagen
from temas import TEMAS


def main():
    p = argparse.ArgumentParser(description="Generador de posts de LinkedIn con Ollama")
    p.add_argument("--tema", default="azar",
                   help="azar (por defecto), una clave de temas.py o cualquier texto libre")
    p.add_argument("--autor", default="")
    p.add_argument("--desde-json", type=Path,
                   help="Regenera la imagen desde un contenido.json corregido a mano")
    p.add_argument("--estilo", choices=[*ESTILOS, "azar"], help="Paleta de colores")
    p.add_argument("--diseno", choices=[*DISENOS, "azar"], help="Distribución de las tarjetas")
    p.add_argument("--formato", choices=[*FORMATOS, "azar"], help="Tamaño de la imagen")
    p.add_argument("--encabezado", choices=[*ENCABEZADOS, "azar"], help="Estilo del título")
    a = p.parse_args()

    if a.desde_json:  # conserva el tema con el que se generó
        guardado = a.desde_json.parent / "tema.txt"
        if a.tema == "azar" and guardado.exists():
            a.tema = guardado.read_text(encoding="utf-8")
    elif a.tema.lower() == "azar":
        a.tema = random.choice(list(TEMAS))
    print(f"Tema: {a.tema}")

    info = TEMAS.get(a.tema.lower(), {"titulo": a.tema, "datos": ""})
    if a.desde_json:
        post = Post.model_validate_json(a.desde_json.read_text(encoding="utf-8"))
        carpeta = a.desde_json.parent
    else:
        post = generar(info["titulo"], info["datos"])
        slug = re.sub(r"\W+", "_", a.tema.lower()).strip("_")[:30]
        carpeta = Path("salida") / f"{datetime.now():%Y%m%d_%H%M%S}_{slug}"
        carpeta.mkdir(parents=True, exist_ok=True)
        (carpeta / "tema.txt").write_text(a.tema, encoding="utf-8")
        (carpeta / "contenido.json").write_text(post.model_dump_json(indent=2), encoding="utf-8")

    # Lo pedido manda; al regenerar se mantiene lo anterior; si no, al azar sin repetir el último.
    opciones = {"estilo": list(ESTILOS), "diseno": list(DISENOS),
                "formato": list(FORMATOS), "encabezado": ENCABEZADOS}
    archivo, ultimo = carpeta / "estilo.txt", Path("salida") / "ultimo.txt"
    leer = lambda f: f.read_text(encoding="utf-8").split() if f.exists() else []
    previo, anterior = leer(archivo) if a.desde_json else [], leer(ultimo)
    elegido = {}
    for i, (nombre, valores) in enumerate(opciones.items()):
        valor = getattr(a, nombre) or (previo[i] if i < len(previo) else "azar")
        if valor == "azar":
            valor = random.choice([v for v in valores if i >= len(anterior) or v != anterior[i]])
        elegido[nombre] = valor
    archivo.write_text(" ".join(elegido.values()), encoding="utf-8")
    ultimo.parent.mkdir(exist_ok=True)
    ultimo.write_text(" ".join(elegido.values()), encoding="utf-8")
    print("Estilo:", " / ".join(elegido.values()))

    hashtags = " ".join("#" + h.lstrip("#").replace(" ", "") for h in post.hashtags)
    (carpeta / "post.txt").write_text(f"{post.descripcion}\n\n{hashtags}\n", encoding="utf-8")
    crear_imagen(post, carpeta / "imagen.png", info.get("formula"), a.autor, **elegido)
    print(f"Listo: {carpeta.resolve()}")
    print("Revisá el contenido antes de publicar: un modelo chico puede equivocarse.")


if __name__ == "__main__":
    main()
