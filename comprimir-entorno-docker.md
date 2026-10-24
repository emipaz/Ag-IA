# Cómo comprimir todo un entorno en un solo archivo para descargarlo

Cuando trabajás en un entorno remoto (un contenedor Docker, JupyterLab, un laboratorio de Coursera, etc.) y necesitás bajar muchos archivos, descargarlos uno por uno te obliga a rearmar las carpetas a mano. La solución es **comprimir todo en un único archivo** que mantenga la estructura, y descargar solo ese.

---

## Opción 1: Python (genera un `.zip`)

Sirve cuando el entorno tiene Python pero **no** tiene el comando `zip`.

```bash
python3 -c "import shutil; shutil.make_archive('/tmp/app', 'zip', '/', 'app')"
```

Cómo leerlo:

| Parte | Qué hace |
|-------|----------|
| `'/tmp/app'` | Ruta y nombre del archivo de salida (sin extensión). Acá crea `/tmp/app.zip` |
| `'zip'` | Formato del archivo |
| `'/'` | Carpeta base desde donde se arma la ruta |
| `'app'` | Carpeta a comprimir (relativa a la base) |

El `.zip` resultante mantiene la estructura, con `app/` como carpeta raíz dentro.

> **Ojo:** si en vez de `/tmp/app` usás `~/app`, el archivo queda en el home (por ejemplo `/root/app.zip`), no en la carpeta donde estás parado.

---

## Opción 2: tar (genera un `.tar.gz`)

```bash
tar -czf /tmp/app.tar.gz -C / app
```

- `-c` crea el archivo, `-z` lo comprime con gzip, `-f` indica el nombre.
- `-C /` hace que tar trabaje desde la raíz, así dentro del archivo queda `app/...` y no la ruta absoluta completa.

Para descomprimir:

```bash
tar -xzf app.tar.gz
```

### Excluir carpetas pesadas

```bash
tar -czf /tmp/app.tar.gz --exclude='__pycache__' --exclude='node_modules' --exclude='.git' -C / app
```

---

## Paso clave: dejar el archivo donde puedas descargarlo

El explorador de archivos de Jupyter solo muestra una carpeta (por ejemplo `/app`). Si el zip queda en otro lado (`/tmp`, `~`), **no lo vas a ver**.

Armalo en `/tmp` y después movelo a la carpeta visible:

```bash
python3 -c "import shutil; shutil.make_archive('/tmp/app', 'zip', '/', 'app')" && mv /tmp/app.zip /app/
```

Usar `/tmp` primero evita que el zip intente incluirse a sí mismo dentro de la carpeta que está comprimiendo.

---

## Descargarlo

**Desde JupyterLab:**
1. Tocá el botón de refrescar (flecha circular) en el explorador de archivos.
2. Clic derecho sobre `app.zip`.
3. **Download**.

> JupyterLab no permite descargar carpetas completas, solo archivos. Por eso hay que comprimir primero.

**Desde Docker (en tu máquina, fuera del contenedor):**

```bash
docker cp <nombre_contenedor>:/tmp/app.zip .
```

El nombre o ID del contenedor lo ves con `docker ps`.

---

## Verificar que se creó

```bash
ls -lh /app/app.zip
```

Si querés ver qué hay adentro sin descomprimir:

```bash
python3 -m zipfile -l /app/app.zip
```

---

## Plantilla para reutilizar

Cambiá `MI_CARPETA` por la carpeta que quieras comprimir:

```bash
python3 -c "import shutil; shutil.make_archive('/tmp/backup', 'zip', '/', 'MI_CARPETA')" && mv /tmp/backup.zip /MI_CARPETA/
```

Después refrescá el explorador y descargá `backup.zip`.
