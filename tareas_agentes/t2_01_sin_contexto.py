from pathlib import Path
import ollama
from t1_01_chat import MODELO


def documentos():
    for ruta in sorted(Path("documentos").glob("*.txt")):
        yield ruta.name, ruta.read_text(encoding="utf-8")


if __name__ == "__main__":
    q = input("Pregunta: ")
    todo = "\n".join(t for _, t in documentos())
    print("Palabras", len(todo.split()), "Estimación", len(todo)//4)
    for modo, texto in [("A", ""), ("B", todo)]:
        r = ollama.chat(model=MODELO, messages=[dict(role="user", content=texto+"\nResponde brevemente: "+q)],
                        options={"num_ctx":8192, "temperature":0}, think=False)
        print(modo, r.prompt_eval_count, r.message.content)
