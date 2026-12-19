# Mai Secure · Agentes Inteligentes

Avance del 18 de diciembre. Simulación defensiva local en Python 3.12 con biblioteca estándar, SQLite y Qwen3:8b. No conecta a Cloudflare ni altera tráfico real.

## Inicio

Instala Python y Ollama, ejecuta `ollama pull qwen3:8b` y abre Ollama (o ejecuta `ollama serve`). Desde la carpeta del repositorio:

| Actividad | Comando | Ejercicio |
|---|---|---|
| 1 · Chat | `python chat.py` | Pregunta «¿Qué es un falso positivo?» y luego «Dame un ejemplo». Usa /limpiar o /salir. |
| 2 · RAG | `python rag.py` | Pregunta «¿Por qué los recursos CSS generan falsos positivos?» y revisa recursos.txt#1. Usa /salir. |
| 3 · Estudio | `python estudio.py` | Escribe «recursos CSS», contesta la pregunta y compara tu respuesta con la fuente. |
| Aplicación al proyecto | `python agente.py --caso 2` | Examina las herramientas elegidas, la decisión y el bloqueo verificado. |

El chat conserva hasta seis turnos en memoria. RAG lee documentos TXT en UTF-8 de documentos/, divide en segmentos de 750 caracteres con 100 de solapamiento y selecciona hasta dos por coseno de frecuencias. Requiere coincidencia léxica. El tutor recupera evidencia y Qwen elige explicar o preguntar. Python limita el ciclo a tres rondas y solicita retroalimentación tras la respuesta.

El agente recibe datos sintéticos sin etiqueta. Python restringe las acciones, exige investigar antes de decidir y permite bloquear solo con evidencia de umbral. Cada escenario comienza libre. La bitácora local mai.db guarda la traza y el vencimiento simulado a diez minutos. El límite de diez iteraciones evita ciclos indefinidos.

## Verificación

- `python -m unittest -v` ejecuta siete pruebas sin Ollama.
- `python agente.py --base --evaluar` aplica reglas fijas.
- `python agente.py --evaluar` usa Qwen a temperatura 0.1.

En una corrida de diez escenarios aislados, las reglas acertaron 8/10 (2 falsos positivos entre 6 legítimos, 0 omisiones entre 4 amenazas, 0.001 s de media). Qwen acertó 10/10 (0 falsos positivos, 0 omisiones, 4.041 s de media). Los casos 3 y 7 muestran cómo el volumen de CSS e imágenes puede engañar al umbral. La muestra es pequeña, sintética y conocida durante el diseño. Estos resultados pueden variar y no estiman el rendimiento en producción.

## Demostración de depuración

La rama demo/error-umbral introduce deliberadamente un error de frontera. Para ensayar sin modificar la rama publicada:

~~~sh
git fetch origin
git switch -c ensayo origin/demo/error-umbral
python agente.py --base --caso 4
python -m unittest test_mai.Pruebas.test_limite
~~~

El caso contiene exactamente 30 solicitudes públicas exitosas en 60 segundos. La prueba espera permitir. En la función regla de agente.py cambia `cantidad >= 30` por `cantidad > 30`. Conserva el umbral inclusivo de cinco rutas sensibles. Repite ambos comandos y ejecuta la suite completa. El bloqueo debe desaparecer y las siete pruebas deben pasar. Guarda la corrección en ensayo antes de volver a main.

## Prácticas individuales del 18 de diciembre

Los programas de las guías se encuentran en [tareas_agentes](tareas_agentes). Los tres ZIP de [entregas](entregas) incluyen cada reporte como reporte.pdf. Para reproducir el trabajo desde GitHub usa la carpeta común porque las tareas 2 y 3 importan módulos de las anteriores.

~~~powershell
cd tareas_agentes
python -m pip install -r requirements.txt
ollama pull qwen3:4b-instruct-2507-q4_K_M
ollama pull qwen3-embedding:0.6b
python t1_01_chat.py
python t1_02_sistema.py
python t1_03_memoria.py
python t1_04_web.py
python t2_01_sin_contexto.py
python t2_02_embeddings.py
python t2_03_similitud.py
python t2_04_recuperar.py
python t2_05_rag.py
python t3_asistente.py
python t3_evaluar.py
python -m unittest -v
~~~

En el chat usa salir para terminar. Cambia CON_MEMORIA o USAR_WEB al comparar. El índice se genera en el paso 02 y debe reconstruirse tras editar los documentos. La variante Instruct utiliza 4B parámetros y evita las respuestas truncadas observadas con la plantilla de qwen3:4b. El simulador de la raíz sigue usando Qwen3 8B.

El buscador ddgs realiza consultas externas. Usa datos ficticios y revisa cada escritura. Las pruebas incluyen una preferencia simulada. Para repetirlas sin alterar la evidencia trabaja sobre una copia, con una carpeta notas vacía y sin los archivos de bitácora y memoria. Crea repaso.txt con la clave Ámbar antes de la evaluación. Las notas existentes se protegen contra sobrescritura. Evita publicar información privada en tus propias trazas.
