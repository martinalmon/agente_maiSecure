# Episodio 3 · El buscador descarta la consulta CSS

El documento recursos.txt menciona CSS. La condición de longitud elimina las siglas de tres letras antes de calcular la similitud. Comprueba la recuperación sin llamar al modelo. Esta prueba corresponde al buscador local del proyecto, no al índice de embeddings de la práctica 2.

## Reproducir en una rama de ensayo

Desde la raíz de Mai Secure, con los cambios previos guardados, ejecuta una vez los dos primeros comandos. El ensayo conserva intacta la rama de referencia.

~~~sh
git fetch origin
git switch -c ensayo-03 origin/episodio-03/rag-css
python -m unittest -v test_episodio
~~~

Explica el resultado esperado y el observado. Esta prueba reproduce una limitación del código original. Si la entrada es simulada, indícalo en la grabación.

## Corrección de referencia

En rag.py, localiza esta expresión o bloque.

~~~python
len(t) > 3
~~~

Para ensayar, escribe el cambio a mano y explica por qué resuelve el fallo.

~~~python
(len(t) > 3 or t == "css")
~~~

Ejecuta python -m unittest -v desde la raíz. Las ocho pruebas deben pasar. Guarda el cambio con un commit en tu rama de ensayo antes de cambiar de episodio. Las ramas parten de main de forma independiente. Para la entrega final integra los cambios mostrados y vuelve a evaluar el proyecto.
