# Episodio 2 · El ciclo acepta una acción sin justificación

Una respuesta simulada pide investigar sin aportar motivo. Python intenta acceder a la clave ausente y genera KeyError. Valida el contrato antes de despachar cualquier herramienta. La prueba espera un rechazo controlado.

## Reproducir en una rama de ensayo

Desde la raíz de Mai Secure, con los cambios previos guardados, ejecuta una vez los dos primeros comandos. El ensayo conserva intacta la rama de referencia.

~~~sh
git fetch origin
git switch -c ensayo-02 origin/episodio-02/accion-incompleta
python -m unittest -v test_episodio
~~~

Explica el resultado esperado y el observado. Esta prueba reproduce una limitación del código original. Si la entrada es simulada, indícalo en la grabación.

## Corrección de referencia

En agente.py, localiza esta expresión o bloque.

~~~python
            accion = respuesta.get("accion")
~~~

Para ensayar, escribe el cambio a mano y explica por qué resuelve el fallo.

~~~python
            if not isinstance(respuesta, dict) or not isinstance(respuesta.get("motivo"), str) or not respuesta["motivo"].strip():
                raise ValueError("Falta un motivo válido")
            accion = respuesta.get("accion")
~~~

Ejecuta python -m unittest -v desde la raíz. Las ocho pruebas deben pasar. Guarda el cambio con un commit en tu rama de ensayo antes de cambiar de episodio. Las ramas parten de main de forma independiente. Para la entrega final integra los cambios mostrados y vuelve a evaluar el proyecto.
