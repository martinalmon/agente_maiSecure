import ollama
from t1_01_chat import MODELO

SISTEMAS = {
    "tutor": "Tutor paciente. Explica en español con un ejemplo breve y termina con una pregunta.",
    "telegrama": "Responde en español en máximo 12 palabras sin saludos ni emojis.",
    "guardian": "Responde solo sobre Python. Para todo lo demás responde exactamente: Solo respondo sobre Python.",
    "mio": "Eres Mai Secure. En español distingue Evidencia y Acción simulada en dos frases. Nunca afirmes una intrusión por un 404 aislado."
}


def probar(q):
    for nombre, sistema in SISTEMAS.items():
        r = ollama.chat(model=MODELO, think=False, messages=[
            dict(role="system", content=sistema), dict(role="user", content=q)])
        print(nombre, r.message.content)


if __name__ == "__main__":
    probar(input("Pregunta: "))
