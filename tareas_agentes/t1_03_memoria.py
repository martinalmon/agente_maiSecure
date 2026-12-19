import ollama
from t1_01_chat import MODELO

CON_MEMORIA = True


def conversar(entradas, memoria=CON_MEMORIA):
    historial = []
    for texto in entradas:
        if texto == "salir":
            return
        if not memoria:
            historial.clear()
        historial.append(dict(role="user", content=texto))
        r = ollama.chat(model=MODELO, messages=historial, think=False)
        historial.append(r.message)
        print(texto, "|", r.prompt_eval_count, "|", r.message.content)


if __name__ == "__main__":
    conversar(iter(lambda: input("Tú: "), "salir"))
