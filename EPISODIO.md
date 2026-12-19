# Episodio 4 · El cliente entrega texto incompleto como respuesta final

El experimento simula la señal de fin por límite de tokens de Ollama. El cliente devuelve el fragmento sin avisar. Comprueba el motivo de fin antes de usar el texto. En una prueba con el modelo puedes bajar num_predict para observar el límite.

## Reproducir en una rama de ensayo

Desde la raíz de Mai Secure, con los cambios previos guardados, ejecuta una vez los dos primeros comandos. El ensayo conserva intacta la rama de referencia.

~~~sh
git fetch origin
git switch -c ensayo-04 origin/episodio-04/respuesta-truncada
python -m unittest -v test_episodio
~~~

Explica el resultado esperado y el observado. Esta prueba reproduce una limitación del código original. Si la entrada es simulada, indícalo en la grabación.

## Corrección de referencia

En chat.py, localiza esta expresión o bloque.

~~~python
            return json.load(respuesta)["message"]["content"].strip()
~~~

Para ensayar, escribe el cambio a mano y explica por qué resuelve el fallo.

~~~python
            datos = json.load(respuesta)
            if datos.get("done_reason") == "length":
                raise RuntimeError("Respuesta truncada por límite de tokens")
            return datos["message"]["content"].strip()
~~~

Ejecuta python -m unittest -v desde la raíz. Las ocho pruebas deben pasar. Guarda el cambio con un commit en tu rama de ensayo antes de cambiar de episodio. Las ramas parten de main de forma independiente. Para la entrega final integra los cambios mostrados y vuelve a evaluar el proyecto.
