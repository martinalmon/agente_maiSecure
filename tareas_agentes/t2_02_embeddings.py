import json
from pathlib import Path
import ollama
from t2_01_sin_contexto import documentos

EMBED = "qwen3-embedding:0.6b"
PALABRAS, TRASLAPE = 150, 30


def vectores(textos):
    return ollama.embed(model=EMBED, input=textos).embeddings


def indexar():
    indice = []
    for nombre, texto in documentos():
        palabras = texto.split()
        for i, inicio in enumerate(range(0, len(palabras), PALABRAS-TRASLAPE), 1):
            indice.append(dict(fuente=f"{nombre}#{i}", texto=" ".join(palabras[inicio:inicio+PALABRAS])))
            if inicio + PALABRAS >= len(palabras):
                break
    if not indice:
        raise ValueError("Faltan documentos TXT")
    for fila, vector in zip(indice, vectores([f["texto"] for f in indice]), strict=True):
        fila["vector"] = vector
    Path("indice.json").write_text(json.dumps(indice), encoding="utf-8")
    print("Fragmentos", len(indice), "Dimensión", len(indice[0]["vector"]))


if __name__ == "__main__":
    indexar()
