# Episodio 1 · La regla bloquea recursos legítimos

El caso 3 tiene 40 solicitudes CSS correctas y el 7 tiene 55 imágenes. Ambos quedaron bloqueados en la evaluación original. Ejecuta también python agente.py --base --evaluar. La mejora solo aplica al simulador. Mantén la regla original en main para la comparación de referencia.

## Reproducir en una rama de ensayo

Desde la raíz de Mai Secure, con los cambios previos guardados, ejecuta una vez los dos primeros comandos. El ensayo conserva intacta la rama de referencia.

~~~sh
git fetch origin
git switch -c ensayo-01 origin/episodio-01/falsos-positivos
python -m unittest -v test_episodio
~~~

Explica el resultado esperado y el observado. Esta prueba reproduce una limitación del código original. Si la entrada es simulada, indícalo en la grabación.

## Corrección de referencia

En agente.py, localiza esta expresión o bloque.

~~~python
def regla(tipo, cantidad, codigo):
~~~

Para ensayar, escribe el cambio a mano y explica por qué resuelve el fallo.

~~~python
def regla(tipo, cantidad, codigo):
    if tipo in ("CSS", "imagenes") and codigo == 200:
        return "permitir"
~~~

Ejecuta python -m unittest -v desde la raíz. Las ocho pruebas deben pasar. Guarda el cambio con un commit en tu rama de ensayo antes de cambiar de episodio. Las ramas parten de main de forma independiente. Para la entrega final integra los cambios mostrados y vuelve a evaluar el proyecto.
