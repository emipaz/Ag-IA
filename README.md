# Agentes IA 

## Repo apoyo

## Instalación del entorno con `uv`

Este proyecto requiere Python 3.12. `uv` creará el entorno virtual en `.venv` e instalará las dependencias definidas en `pyproject.toml` y `uv.lock`.

### Windows (PowerShell)

1. Instalá `uv`:

   ```powershell
   powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
   ```

   Cerrá y volvé a abrir PowerShell, y comprobá la instalación:

   ```powershell
   uv --version
   ```

2. Desde la carpeta raíz del repositorio, instalá Python 3.12 y sincronizá el entorno:

   ```powershell
   uv python install 3.12
   uv sync
   ```

3. Para iniciar JupyterLab:

   ```powershell
   uv run jupyter lab
   ```

La activación manual del entorno es opcional. Si la necesitás, ejecutá:

```powershell
.\.venv\Scripts\Activate.ps1
```
