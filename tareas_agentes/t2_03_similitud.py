from math import hypot
import json
from pathlib import Path
from t2_02_embeddings import vectores


def coseno(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))/(hypot(*a)*hypot(*b))


def recuperar(q, k=3):
    indice = json.loads(Path("indice.json").read_text(encoding="utf-8"))
    v = vectores([q])[0]
    return sorted(((coseno(v, f["vector"]), f["fuente"], f["texto"]) for f in indice), reverse=True)[:k]


if __name__ == "__main__":
    for a, b in [("El perro ladra en el patio", "Un can hace ruido afuera de la casa"),
                 ("El perro ladra en el patio", "La tasa de interés subió este mes"),
                 ("¿Cuándo es el examen?", "La evaluación será el 8 de enero")]:
        print(round(coseno(*vectores([a,b])), 4), a, "|", b)
    for s, fuente, texto in recuperar(input("Consulta: ")):
        print(round(s, 4), fuente, texto[:170])
