import json
import urllib.request

MODELO = "qwen3:8b"


def consultar(mensajes, esquema=None, temperatura=0.1):
    datos = dict(model=MODELO, messages=mensajes, stream=False, think=False,
                 options=dict(temperature=temperatura, num_predict=600))
    if esquema:
        datos["format"] = esquema
    solicitud = urllib.request.Request("http://127.0.0.1:11434/api/chat",
        json.dumps(datos).encode(), {"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(solicitud, timeout=120) as respuesta:
            return json.load(respuesta)["message"]["content"].strip()
    except OSError as error:
        raise RuntimeError("Revisa ollama serve y ollama pull qwen3:8b") from error


def chat():
    sistema = dict(role="system", content="Eres Mai Secure. Enseña seguridad defensiva en español con ejemplos sintéticos. Distingue evidencia de hipótesis.")
    historial = []
    while True:
        texto = input("Tú (/salir o /limpiar)> ").strip()
        if texto == "/salir":
            break
        if texto == "/limpiar":
            historial.clear()
        elif texto:
            historial.append(dict(role="user", content=texto))
            respuesta = consultar([sistema] + historial[-11:])
            print("Mai>", respuesta)
            historial.append(dict(role="assistant", content=respuesta))


if __name__ == "__main__":
    chat()
