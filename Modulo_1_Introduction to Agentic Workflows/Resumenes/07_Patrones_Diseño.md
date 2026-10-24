# 🎨 Patrones de Diseño para Agentes

## ¿Qué es un Patrón de Diseño?

Es una **forma comprobada de estructurar un agente** que funciona bien.

Como una receta que muchos chefs usan porque **siempre funciona bien**.

---

## 🔄 Patrón 1: Reflexión (Reflection)

### ¿Qué Hace?
El agente **se revisa a sí mismo** y mejora su trabajo.

### Flujo

```
PASO 1: Generar (v1)
  Agente: "Escribe un código Python"
  [Escribe código básico]

PASO 2: Reflexionar (Auto-crítica)
  Agente: "Léeme el código que escribí
           ¿Tiene errores?
           ¿Es eficiente?
           ¿Se puede mejorar?"
  [Se revisa a sí mismo]

PASO 3: Criticar
  Agente: "El código tiene:
           - Bug en línea 5
           - Ineficiente en línea 12"

PASO 4: Mejorar (v2)
  Agente: "Corrijo basado en la crítica"
  [Escribe código mejorado]

PASO 5: ¿Más mejoras?
  Agente: "¿Necesito revisar de nuevo?"
  Si SÍ → vuelve al PASO 2
  Si NO → Entrega v2 final
```

### Visualización

```
        Escribe Código
              ↓
        [Código v1]
              ↓
        Se auto-revisa
              ↓
        Encuentra problemas
              ↓
        Mejora código
              ↓
        [Código v2 - Mejor]
```

### Ventajas
✅ A veces genera mejoras significativas  
✅ Fácil de implementar  
✅ Funciona con cualquier LLM  

### Desventajas
❌ No siempre detecta el mismo tipo de errores  
❌ Puede ser lento (requiere múltiples pasadas)  

### Ejemplo Real

```
Prompt de Reflexión:

"Aquí hay un código que generé:

[código aquí]

Por favor:
1. Verifica la lógica
2. Busca bugs
3. Sugiere mejoras
4. Proporciona código mejor"
```

---

## 🔧 Patrón 2: Uso de Herramientas (Tool Use)

### ¿Qué Hace?
El agente **usa herramientas/funciones** para hacer cosas.

### Herramientas Disponibles

```
Búsqueda web → "Busca sobre tecnología blockchain"
Código      → "Ejecuta este Python y dime el resultado"
Email       → "Envía este email a un cliente"
Base datos  → "Trae el registro del cliente ID 123"
Cálculo     → "Resuelve esta ecuación matemática"
```

### Flujo

```
USUARIO: "¿Cuál es el mejor café según reseñas?"
         ↓
AGENTE piensa: "Necesito herramienta de búsqueda"
         ↓
AGENTE usa: web_search("mejores cafés reseñas")
         ↓
HERRAMIENTA devuelve: [Links a Yelp, Google, etc.]
         ↓
AGENTE usa: fetch_webpage("https://...")
         ↓
HERRAMIENTA devuelve: [Contenido de página]
         ↓
AGENTE responde: "Los mejores cafés son:
                  1. Café X (4.8/5)
                  2. Café Y (4.7/5)"
```

### Ejemplo: Inversión con Interés Compuesto

```
USUARIO: "Si invierto $100 con 5% anual,
          ¿cuánto tengo en 10 años?"
         ↓
AGENTE piensa: "Necesito una herramienta de código"
         ↓
AGENTE usa: code_execute("""
  amount = 100
  rate = 0.05
  years = 10
  result = amount * (1 + rate) ** years
  print(result)
""")
         ↓
HERRAMIENTA devuelve: 162.89
         ↓
AGENTE responde: "Tendrás $162.89"
```

### Ventajas
✅ Accede a información fresca  
✅ Resuelve problemas reales  
✅ Muy poderoso  

---

## 📋 Patrón 3: Planificación (Planning)

### ¿Qué Hace?
El agente **decide QUÉ PASOS tomar** (no el programador).

### Flujo

```
USUARIO: "Genera una imagen de una chica 
          leyendo un libro en la misma pose
          que el chico en esta otra imagen.
          Luego describe la nueva imagen en voz."
         ↓
AGENTE piensa: "¿Qué pasos necesito?
               1. Detectar pose del chico
               2. Generar imagen de chica con esa pose
               3. Convertir imagen a texto
               4. Convertir texto a voz"
         ↓
AGENTE ejecuta (en orden):
  Paso 1: pose_detector(imagen_chico) → pose_vector
  Paso 2: image_generator(pose_vector) → imagen_chica
  Paso 3: image_to_text(imagen_chica) → descripción
  Paso 4: text_to_speech(descripción) → audio
         ↓
AGENTE devuelve: [imagen, audio]
```

### Lo Importante
**El agente DECIDIÓ los pasos**, no fue programado.

### Ventajas
✅ Muy flexible  
✅ Resuelve problemas complejos  
✅ Adapta los pasos a la tarea  

### Desventajas
❌ Difícil de controlar  
❌ Puede hacer decisiones inesperadas  
❌ Más experimental  

---

## 👥 Patrón 4: Multi-Agente (Multi-Agent Collaboration)

### ¿Qué Hace?
**Múltiples agentes** trabajan juntos, cada uno con un rol.

### Ejemplo: Escribir un Folleto de Marketing

```
TAREA: "Crea un folleto marketing para producto X"
       ↓
┌──────────────────────────────────────┐
│         MÚLTIPLES AGENTES            │
├──────────────────────────────────────┤
│                                      │
│  👨 Agente Investigador              │
│  "Busca datos sobre el mercado"      │
│  → Encuentra 5 datos clave           │
│                                      │
│  📝 Agente Escritor/Marketer         │
│  "Escribe el contenido marketing"    │
│  → Escribe copy persuasivo           │
│  (Usa datos del investigador)        │
│                                      │
│  ✏️ Agente Editor                    │
│  "Revisa y pulida el texto"          │
│  → Mejora redacción                  │
│  (Revisa el trabajo del escritor)    │
│                                      │
└──────────────────────────────────────┘
       ↓
RESULTADO: Folleto profesional y convincente
```

### Ejemplo Real: ChatDev (Software Virtual Company)

```
Tarea: "Crea un juego simple en Python"
       ↓
👔 CEO (Chief Executive Officer)
   "¿Qué necesitamos?"
   
💻 Programmer (Programador)
   "Escribo el código"
   
🧪 Tester (Probador)
   "Busco bugs"
   
🎨 Designer (Diseñador)
   "Creo la interfaz"
       ↓
RESULTADO: Juego completo
```

### Ventajas
✅ Resultados mejores (diversidad)  
✅ Cada agente es especialista  
✅ Puede resolver problemas muy complejos  

### Desventajas
❌ Complejo de coordinar  
❌ Más lento (múltiples IAs)  
❌ Difícil de predecir  

---

## 📊 Comparación de Patrones

| Patrón | Complejidad | Control | Resultado | Uso |
|--------|-----------|---------|-----------|-----|
| **Reflexión** | Baja | Alto | Bueno | Mejorar outputs |
| **Herramientas** | Media | Medio | Muy Bueno | Tareas reales |
| **Planificación** | Media-Alta | Bajo | Excelente | Tareas complejas |
| **Multi-Agente** | Muy Alta | Muy Bajo | Excelente | Proyectos complejos |

---

## 🔗 Cómo Combinarlos

### Ejemplo: Agente Investigación Completo

```
USUARIO: "Escribe reporte sobre blockchain"
         ↓
1. PLANIFICACIÓN
   Agente: "¿Qué necesito? Datos recientes,
            definición, usos, riesgos"
         ↓
2. HERRAMIENTAS
   Agente: "Busca en web, descarga PDFs"
         ↓
3. MULTI-AGENTE
   - Agente 1 (Investigador): "Busca datos"
   - Agente 2 (Escritor): "Escribe reporte"
   - Agente 3 (Editor): "Revisa"
         ↓
4. REFLEXIÓN
   Cada agente: "¿Puedo mejorar?"
         ↓
RESULTADO: Reporte profundo, bien escrito, editado
```

---

## 💡 Cuándo Usar Cada Patrón

### Reflexión
- ✅ Cuando la IA generó algo pero lo puedes mejorar
- ✅ Procesamiento de código
- ✅ Escritura

### Herramientas
- ✅ Cuando necesitas datos frescos
- ✅ Cálculos complejos
- ✅ Acceso a información externa

### Planificación
- ✅ Tareas muy complejas
- ✅ Múltiples pasos desconocidos
- ✅ Proyectos creativos

### Multi-Agente
- ✅ Proyectos REALMENTE complejos
- ✅ Diferentes especialidades necesarias
- ✅ Cuando una IA no es suficiente

---

## 🎯 Lo Importante a Recordar

✅ Estos patrones son **combinables**  
✅ Empieza simple (reflexión + herramientas)  
✅ Evoluciona a más complejo según sea necesario  
✅ La mejor solución combina múltiples patrones  

---

## 🎬 Conclusión: Tienes las Herramientas

Ahora sabes:
- ✅ Qué es un Agente
- ✅ Cómo descomponer tareas
- ✅ Cómo evaluar agentes
- ✅ Cómo estructurar agentes

**¡Ya puedes construir agentes!**

---

## Próximos Módulos (Detalles Profundos)

1. 🔄 **Reflexión** en profundidad
2. 🔧 **Herramientas** (APIs, códigos, etc.)
3. 📋 **Evaluaciones avanzadas**
4. 👥 **Multi-agente avanzado**
