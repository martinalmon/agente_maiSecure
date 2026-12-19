import ollama

MODELO = "qwen3:4b-instruct-2507-q4_K_M"


def probar(pregunta, flujo=False):
    datos = [dict(role="user", content=pregunta)]
    salida = ollama.chat(model=MODELO, messages=datos, think=False, stream=flujo)
    for parte in salida if flujo else [salida]:
        print(parte.message.content, end="", flush=True)
    print(f" [entrada {parte.prompt_eval_count}, salida {parte.eval_count}]")


if __name__ == "__main__":
    q = input("Pregunta: ")
    for modo in (False, True):
        print("B flujo" if modo else "A completo")
        probar(q, modo)
