# Instalar Aisuite Localmente desde el Clone

Esta guía explica cómo instalar y usar **aisuite** desde el clon localizado en este proyecto, en lugar de usar la versión instalada desde PyPI.

## Objetivo

Usar la versión modificada o específica del clon de aisuite en lugar de la versión publicada, permitiendo:
- Personalizaciones locales sin publicar al PyPI
- Desarrollo rápido con iteraciones inmediatas
- Uso de features en desarrollo

## Pasos para Instalar

### 1. Copiar el Clon de Aisuite

```powershell
# Desde el directorio donde tienes el clone de aisuite
xcopy "C:\ruta\al\clon\aisuite" "D:\Ai Agents on Coursera\Agentic AI DeepLearnind-AI\aisuite" /E /I /H
```

### 2. Actualizar pyproject.toml

Modificar el archivo `pyproject.toml` para usar el paquete local:

```toml
# Buscar y cambiar:
dependencies = [
    "aisuite==0.1.11",
    # ... otras dependencias
]

# A:
dependencies = [
    "aisuite = {path = "./aisuite"}",
    # ... otras dependencias
]
```

### 3. Instalar en Modo Editables con uv

```powershell
cd D:\Ai Agents on Coursera\Agentic AI DeepLearnind-AI
uv pip install -e aisuite/
```

O instalar todas las dependencias del proyecto en modo editable:

```powershell
uv pip install -e .
```

### 4. Verificar la Instalación

```powershell
python -c "import aisuite; print(aisuite.__version__)"
# Debería mostrar la versión del clone (ej: 0.1.11 desde la ruta local)
```

### 5. Configurar API Keys

Las claves de API se configuran como environment variables (no se exponen en el código):

```powershell
# Windows PowerShell
export OPENAI_API_KEY="tu-openai-key"
export ANTHROPIC_API_KEY="tu-anthropic-key"
```

O crear un archivo `.env` en la raíz del proyecto:

```
OPENAI_API_KEY=tu-openai-key
ANTHROPIC_API_KEY=tu-anthropic-key
```

### 6. Probar la Conexión

```python
import aisuite as ai

client = ai.Client()

# Probar con OpenAI
response = client.chat.completions.create(
    model="openai:gpt-4o",
    messages=[{"role": "user", "content": "Hola, ¿cómo estás?"}]
)
print(response.choices[0].message.content)

# Probar con Anthropic
response = client.chat.completions.create(
    model="anthropic:claude-3-5-sonnet-20240620",
    messages=[{"role": "user", "content": "Hola, ¿cómo estás?"}]
)
print(response.choices[0].message.content)
```

## Ventajas del Modo Editables (`-e`)

- **Reflexión inmediata**: Modificaciones en el código del clone se reflejan al instante sin necesidad de reinstalar
- **Desarrollo ágil**: Ideal para iterar sobre cambios en aisuite durante el desarrollo
- **Sin publicar**: Mantiene las modificaciones en entorno local sin afectar el índice de PyPI

## Solución de Problemas

| Problema | Solución |
|----------|----------|
| `ModuleNotFoundError: No module named 'aisuite'` | Verificar que `uv pip install -e aisuite/` se ejecutó correctamente |
| Versión antigua cached | `uv cache purge && uv pip install -e aisuite/` |
| Conflicto de versiones | Revisar `uv.lock` y asegurar compatibilidad con otras dependencias |
| API Key no reconocida | Verificar que las env vars estén configuradas en el `.venv` activo |

## Comandos Útiles

```powershell
# Ver versión instalada
python -c "import aisuite; print(aisuite.__version__)"

# Limpiar cache y reinstalar
uv cache purge
uv pip install -e aisuite/

# Listar packages instalados en el venv
uv pip list

# Actualizar el clone desde origen git
cd D:\ruta\al\clon\aisuite
git pull
# Luego en el proyecto:
uv pip install -e aisuite/ --upgrade
```