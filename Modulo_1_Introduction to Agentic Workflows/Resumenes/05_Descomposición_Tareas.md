# Descomposición de tareas

## Idea central

Una tarea compleja puede convertirse en un flujo de trabajo agéntico al dividirla en pasos y asignar cada paso a un LLM, una herramienta o una combinación de ambos. Para cada paso, conviene preguntarse:

1. ¿Puede realizarlo un LLM o una herramienta disponible?
2. Si no, ¿cómo lo haría una persona y se puede dividir en pasos más pequeños?

## Ejemplos

### Investigar y escribir un ensayo

La generación directa puede quedarse en aspectos superficiales. Un flujo más completo puede pedirle al LLM que prepare un esquema, genere términos de búsqueda, use los resultados de una búsqueda web y redacte el ensayo a partir de ellos.

Si el resultado queda desarticulado, se puede descomponer aún más la redacción: crear un borrador, revisarlo e identificar cambios, y luego corregirlo. El flujo puede iterarse hasta alcanzar el nivel de calidad deseado.

### Responder consultas sobre pedidos

1. Extraer del correo datos como quién escribe, qué pidió y el número de pedido.
2. Consultar los registros pertinentes mediante una función o una consulta a la base de datos.
3. Redactar y enviar la respuesta con la información recuperada.

### Procesar facturas

Después de convertir el PDF a texto, extraer datos como el emisor, la dirección, la fecha de vencimiento y el importe. Luego, usar una función para comprobar la información y guardarla en un registro de la base de datos.

## Componentes que se pueden combinar

- **LLM o modelo multimodal:** generar texto, decidir qué función llamar y extraer información.
- **Modelos especializados:** por ejemplo, convertir PDF a texto, convertir texto a voz o analizar imágenes.
- **APIs y otras herramientas:** buscar en la web, consultar datos en tiempo real, enviar correos o revisar calendarios.
- **Recuperación de información:** consultar bases de datos o usar RAG para encontrar texto relevante.
- **Ejecución de código:** ejecutar código para realizar tareas mediante herramientas.

El trabajo de diseño consiste en decidir qué componentes usar y cómo secuenciarlos para completar la tarea.

## Iterar y evaluar

La primera descomposición y el primer flujo pueden necesitar varias rondas de mejora. Evaluar el flujo permite decidir qué cambiar y comprobar si alcanza el rendimiento esperado. El siguiente video trata sobre evaluaciones (*evals*).
