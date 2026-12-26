"""Genera el contenido del post con Ollama y salida JSON estructurada."""
from pydantic import BaseModel, Field, ValidationError

MODELO = "qwen2.5:1.5b"


class Tarjeta(BaseModel):
    titulo: str = Field(min_length=3, max_length=40)
    texto: str = Field(min_length=10, max_length=130)


class Post(BaseModel):
    titulo: str = Field(min_length=5, max_length=70)
    subtitulo: str = Field(min_length=10, max_length=110)
    tarjetas: list[Tarjeta] = Field(min_length=4, max_length=4)
    conclusion: str = Field(min_length=10, max_length=160)
    descripcion: str = Field(min_length=150, max_length=1500)
    hashtags: list[str] = Field(min_length=3, max_length=8)


SISTEMA = (
    "Sos un divulgador de datos e IA. Escribís en español, claro y preciso. "
    "No inventes cifras, fechas ni funciones. Usá solo información segura."
)


def generar(tema: str, datos: str = "", intentos: int = 3) -> Post:
    import ollama

    pedido = f"""Creá el contenido de un post de LinkedIn sobre: {tema}.
Datos de referencia: {datos or 'usá solo conceptos básicos y seguros'}

- titulo: corto. subtitulo: una frase.
- tarjetas: exactamente 4, cada una con un concepto distinto, texto de menos de 120 caracteres.
- conclusion: una idea para recordar.
- descripcion: texto del post, de 3 párrafos cortos, con un gancho al inicio y una pregunta al final.
- hashtags: entre 3 y 6, sin espacios.
Respondé solo con JSON."""
    mensajes = [{"role": "system", "content": SISTEMA},
                {"role": "user", "content": pedido}]
    error = None
    for n in range(1, intentos + 1):
        print(f"Generando con {MODELO} (intento {n}/{intentos})...")
        r = ollama.chat(model=MODELO, messages=mensajes,
                        format=Post.model_json_schema(),
                        options={"temperature": 0.4, "num_predict": 1200, "num_ctx": 4096})
        try:
            return Post.model_validate_json(r.message.content)
        except ValidationError as e:
            error = e
    raise RuntimeError(f"El modelo no devolvió un JSON válido:\n{error}")
