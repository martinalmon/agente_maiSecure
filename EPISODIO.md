# Episodio 5 · La evaluación pierde el número de vueltas

La evaluación conserva solo la decisión y pierde la traza. La versión base investiga y decide en dos pasos por caso. Muestra los pasos de los diez casos. Esta corrección recupera las vueltas. El conteo de tokens del modelo sigue siendo un requisito aparte para la entrega final.

## Reproducir en una rama de ensayo

Desde la raíz de Mai Secure, con los cambios previos guardados, ejecuta una vez los dos primeros comandos. El ensayo conserva intacta la rama de referencia.

~~~sh
git fetch origin
git switch -c ensayo-05 origin/episodio-05/vueltas-omitidas
python -m unittest -v test_episodio
~~~

Explica el resultado esperado y el observado. Esta prueba reproduce una limitación del código original. Si la entrada es simulada, indícalo en la grabación.

## Corrección de referencia

En agente.py, localiza esta expresión o bloque.

~~~python
        resultado = ciclo(db, i, modelo)["decision"]
~~~

Para ensayar, escribe el cambio a mano y explica por qué resuelve el fallo.

~~~python
        registro = ciclo(db, i, modelo)
        resultado = registro["decision"]
        print("Caso", i, "vueltas=" + str(len(registro["pasos"])))
~~~

Ejecuta python -m unittest -v desde la raíz. Las ocho pruebas deben pasar. Guarda el cambio con un commit en tu rama de ensayo antes de cambiar de episodio. Las ramas parten de main de forma independiente. Para la entrega final integra los cambios mostrados y vuelve a evaluar el proyecto.
