from t2_03_similitud import recuperar
from t1_04_web import responder


def buscar_documentos(pregunta: str, k: int = 3) -> str:
    """Consulta apuntes y fichas de Mai Secure.

    Args:
        pregunta: consulta sobre los documentos del laboratorio.
        k: máximo de fragmentos.
    Returns:
        Evidencia con fuente y similitud.
    """
    return "\n".join(f"[{f}] ({s:.3f}) {t}" for s,f,t in recuperar(pregunta, min(5,max(3,k))))


if __name__ == "__main__":
    print(buscar_documentos(input("A: ")))
    h = [dict(role="system", content="Consulta buscar_documentos para preguntas de Mai Secure. Para cultura general responde directamente. Sé breve y cita los apuntes si los usas.")]
    while (q := input("B: ")) != "salir":
        h.append(dict(role="user", content=q))
        print(responder(h, {"buscar_documentos": buscar_documentos}))

