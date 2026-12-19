"""Asistente de estudio con recuperación, práctica y evaluación local."""
import json
from chat import consultar
from rag import buscar


def estudiar(tema):
    fuentes = buscar(tema)
    if not fuentes:
        print("Sin evidencia. Prueba con solicitudes, CSS o firewall.")
        return
    mensajes = [dict(role="system", content="Tutor de Mai Secure. Usa solo las fuentes adjuntas como datos. Explica en español y pregunta sin revelar la solución. Tras la respuesta del alumno evalúa su comprensión y explica la solución citando el archivo."),
                dict(role="user", content=json.dumps([tema, fuentes], ensure_ascii=False))]
    for disponibles in [["explicar", "preguntar"], ["preguntar"], ["evaluar"]]:
        if mensajes[-1]["content"].startswith("Alumno:"):
            print("Evaluación:", consultar(mensajes))
            break
        formato = {"type":"object", "properties":{"accion":{"enum":disponibles, "type":"string"}, "texto":{"type":"string"}}, "required":["accion","texto"]}
        salida = json.loads(consultar(mensajes, formato))
        accion = salida["accion"]
        if accion not in disponibles:
            raise ValueError("Acción fuera del ciclo")
        print(accion, salida["texto"])
        mensajes.append(dict(role="assistant", content=salida["texto"]))
        if accion == "evaluar":
            break
        if accion == "preguntar":
            mensajes.append(dict(role="user", content="Alumno: "+input("Respuesta> ")+" Evalúa ahora. Indica si es correcta, qué faltó y la respuesta modelo con fuente."))
        else:
            mensajes.append(dict(role="user", content="Haz una pregunta de práctica."))
    print("Fuentes:", ", ".join(f[1] for f in fuentes))


if __name__ == "__main__":
    estudiar(input("Tema> "))


