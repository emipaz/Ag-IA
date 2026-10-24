# ✅ Evaluaciones: ¿Funciona mi Agente?

## El Problema

Construiste un agente. ¿Es bueno? ¿Qué está mal? ¿Cómo mejorarlo?

**La respuesta**: Tienes que **medir y evaluar** constantemente.

---

## 📌 La Mejor Práctica

### ❌ Enfoque Malo
```
1. Construyo agente
2. Espero que funcione bien
```

### ✅ Enfoque Bueno
```
1. Construyo agente
2. Lo pruebo
3. Busco errores leyendo outputs
4. Creo tests para esos errores
5. Vuelvo al paso 1 (mejoro)
```

---

## 🔍 Tipo 1: Encontrar Problemas (Manual)

### Cómo Funciona

1. **Genera salidas** del agente (ejemplos reales)
2. **Lee cuidadosamente** las respuestas
3. **Anota problemas** que encuentres
4. **Patrón**: ¿Qué errores se repiten?

### Ejemplo: Agente de Servicio al Cliente

**Problema encontrado** (leyendo outputs):
```
Email de cliente: "¿Cuál es tu mejor producto?"

Respuesta del agente: 
"Nuestro Producto X es fantástico. 
 CompCo hace lo mismo pero peor.
 RivalCo es una basura."

❌ PROBLEMA: Menciona competidores negativamente
```

**Por qué es problema**:
- Los clientes no quieren eso
- Parece unprofesional
- Puede generar demandas

---

## 📊 Tipo 2: Evaluaciones Automáticas (Objetivas)

### ¿Qué son?
Reglas que puedes verificar automáticamente (sí/no, número).

### Ejemplo: Contar Menciones de Competidores

```python
# Pseudocódigo
lista_competidores = ["CompCo", "RivalCo", "OtherCo"]
respuesta_agente = "[output del agente]"

menciones = contar_mencionescompetidores(
    respuesta_agente, 
    lista_competidores
)

if menciones > 0:
    print("❌ ERROR: Menciona competidores")
else:
    print("✅ BIEN: No menciona competidores")
```

### Más Ejemplos de Tests Objetivos

| Evaluación | Objetivo | Verificar |
|-----------|----------|-----------|
| **Menciones de Competidores** | 0 veces | ¿Dice "CompCo"? |
| **Longitud Mínima** | >200 palabras | Len(respuesta) > 200 |
| **Latencia** | <5 segundos | Tiempo_ejecución < 5s |
| **Tasa de Error** | <1% | Errores/Total |
| **Formato Correcto** | Markdown válido | Es Markdown válido? |

---

## 🤖 Tipo 3: Evaluaciones con LLM (Subjetivas)

### ¿Qué es?
Usas OTRA IA para evaluar la salida de TU agente.

### Cómo Funciona

```
TU AGENTE escribe: [Ensayo sobre agujeros negros]
                        ↓
              [Se lo das a OTRO LLM]
                        ↓
OTRO LLM evalúa: "Este ensayo tiene:
                 - Estructura: 4/5
                 - Claridad: 3/5
                 - Profundidad: 4/5
                 - Calificación general: 3.7/5"
```

### Ejemplo Práctico

```
Prompt para el EVALUADOR:

"Lee este ensayo y da:
 
 1. Una calificación 1-5
 2. Puntos positivos
 3. Áreas de mejora
 
 [Copia el ensayo aquí]"
```

### Ventajas y Desventajas

| Ventaja | Desventaja |
|---------|-----------|
| Evalúa cualidad subjetiva | No es perfectamente preciso |
| Detecta problemas complejos | A veces se equivoca |
| Fácil de crear | Requiere otra IA (costo) |

---

## 📋 Tipo 4: Error Analysis (Análisis Profundo)

### ¿Qué es?
Lees TODO lo que hizo el agente paso a paso.

### Ejemplo

```
PASO 1: Planificar outline
  ✅ Outline bien estructurado

PASO 2: Búsqueda 1
  ✅ Busca "agujeros negros descubrimientos 2024"

PASO 3: Descargar artículos
  ✅ Descarga 5 artículos correctamente

PASO 4: Escribir borrador
  ⚠️ PROBLEMA ENCONTRADO:
     - Primera sección confusa
     - No conecta bien con segunda sección

PASO 5: Revisar
  ✅ Detecta el problema en sección 1

PASO 6: Mejorar
  ⚠️ PROBLEMA ENCONTRADO:
     - Mejoró un poco pero no completamente
     - Necesita más iteraciones

CONCLUSIÓN: Agente necesita más pasos de revisión
```

---

## 🎯 El Proceso Completo

### Semana 1: Desarrollar

```
Construyo agente básico
```

### Semana 2: Evaluar

```
Ejecuto 50 ejemplos
Leo las salidas
Encuentro 3 problemas
```

### Semana 3: Mejorar

```
Creo 3 evaluaciones (tests)
Agrego 2 pasos al agente
Ahora 2 de 3 problemas se resuelven
```

### Semana 4: Repetir

```
Ejecuto 50 ejemplos de nuevo
Encuentro 1 problema nuevo
[Vuelvo a semana 2]
```

---

## 📊 Tabla de Evaluaciones para tu Agente

Crea una así:

| Evaluación | Tipo | Frecuencia | Umbral | Estado |
|-----------|------|-----------|--------|--------|
| Sin menciones de competidores | Objetiva | Cada output | 0 menciones | ✅ OK |
| Calidad del ensayo (1-5) | LLM | 10 outputs | ≥4/5 | ⚠️ 3.5/5 |
| Longitud mínima | Objetiva | Cada output | >200 palabras | ✅ OK |
| Coherencia entre secciones | Subjetiva manual | 5 outputs | Bien | ❌ Fallando |
| Tiempo de ejecución | Objetiva | Cada output | <30s | ✅ 15s promedio |

---

## ⚠️ Errores Comunes en Evaluación

### ❌ Error 1: Solo tests "fáciles"
```
❌ MALO: Solo verificar longitud de texto
✅ BIEN: Verificar longitud + calidad + relevancia + tono
```

### ❌ Error 2: No evaluar regularmente
```
❌ MALO: Evaluar una sola vez al final
✅ BIEN: Evaluar después de cada cambio
```

### ❌ Error 3: Ignorar problemas "pequeños"
```
❌ MALO: "Menciona competidores a veces"
✅ BIEN: "¿Por qué menciona? ¿Cómo evitarlo?"
         (Entonces creas un test para esto)
```

---

## 🔄 El Ciclo: Construir-Evaluar-Mejorar

```
           ┌─────────────┐
           │ Construir   │
           │  Agente     │
           └──────┬──────┘
                  ↓
           ┌─────────────┐
           │  Ejecutar   │
           │  en casos   │
           │   reales    │
           └──────┬──────┘
                  ↓
           ┌─────────────┐
           │  Encontrar  │
           │  Problemas  │
           └──────┬──────┘
                  ↓
           ┌─────────────┐
      ┌────→  Crear     │
      │    │  Tests     │
      │    └──────┬──────┘
      │           ↓
      │    ┌─────────────┐
      │    │   Mejorar   │
      │    │   Agente    │
      │    └──────┬──────┘
      │           ↓
      └───────────┘
         (Vuelve a ejecutar)
```

---

## 💡 Lo Importante a Recordar

✅ **Medir desde el inicio**: Antes de mejorar, tienes que saber qué medir  
✅ **Combina métodos**: Algunos automáticos + algunos manuales  
✅ **Itera constantemente**: Construir → Evaluar → Mejorar → Repetir  
✅ **Lee los errores**: Entender POR QUÉ falla es clave para mejora  

---

## 🎬 Próximo: Patrones de Diseño (Cómo Estructurar Agentes)
