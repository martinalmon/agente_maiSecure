from pathlib import Path
import ollama
from t1_01_chat import MODELO
from t2_04_recuperar import buscar_documentos


def rag(pregunta):
    fragmentos = buscar_documentos(pregunta, 3)
    prompt = f"""Responde en una frase usando solo los fragmentos. Cita [archivo.txt#n] después de cada dato.
Si falta la respuesta escribe exactamente: No lo encuentro en tus documentos.
FRAGMENTOS
{fragmentos}
PREGUNTA: {pregunta}"""
    r = ollama.chat(model=MODELO, messages=[dict(role="user", content=prompt)],
                    think=False, options={"temperature":0})
    return r.message.content, r.prompt_eval_count


if __name__ == "__main__":
    for q in Path("preguntas.txt").read_text(encoding="utf-8").splitlines():
        print(q, *rag(q), flush=True)
