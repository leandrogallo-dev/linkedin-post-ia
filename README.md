<<<<<<< HEAD
# linkedin-post-ia
Generador de posts de LinkedIn sobre IA, ML, SQL y Python: texto con Ollama (qwen2.5:1.5b) e infografías creadas con Python, con temas y diseños aleatorios.
=======
# Generador de posts de LinkedIn (Ollama + Python)

Crea `post.txt` (descripción), `imagen.png` (infografía) y `contenido.json`.
Ollama escribe el texto; la imagen la dibuja Python, porque qwen2.5 no genera imágenes.

## Instalación (Python 3.10+)
1. Instalá Ollama desde https://ollama.com y dejalo abierto.
2. `ollama pull qwen2.5:1.5b`
3. `python -m venv .venv`
4. Activar: `.venv\Scripts\activate` (Windows) o `source .venv/bin/activate` (Linux/Mac)
5. `pip install -r requirements.txt`

## Uso
    python main.py --autor "Tu Nombre"      # tema al azar
    python main.py --tema sql
    python main.py                          # todo al azar

Las claves de todos los temas están en `temas.py`.
Las fórmulas en LaTeX solo salen en los temas que tienen `formula`.

## Corregir el texto
Editá `contenido.json` y ejecutá:

    python main.py --desde-json salida/CARPETA/contenido.json

## Estilos
`python main.py` elige tema, paleta, diseño, formato y encabezado al azar.

- `--estilo`: paletas de `estilos.py`
- `--diseno`: lista, grilla, camino, zigzag, bandas, revista, terminal, mosaico, escalera,
  tabla, chat, carpeta, notas, cuaderno
- `--formato`: vertical, cuadrado, historia
- `--encabezado`: izquierda, centrado, banda

Ejemplo: `python main.py --diseno terminal --formato cuadrado`

Para regenerar las láminas de muestra: `python ejemplos.py`
>>>>>>> aba2af8 (first commit)
