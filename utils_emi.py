"""Utilidades compartidas para los laboratorios del curso.

Reúne funciones de visualización, preparación de datos, acceso a modelos y
operaciones SQLite para que los cuadernos puedan reutilizarlas desde la raíz.
"""

import base64
import mimetypes
import os
import random
import re
import sqlite3
from html import escape
from typing import Any

import pandas as pd
from dotenv import load_dotenv
from IPython.display import HTML, display
from openai import OpenAI

_openai_client: OpenAI | None = None


def _get_openai_client() -> OpenAI:
    """Carga la configuración y crea el cliente de OpenAI cuando se necesita."""
    global _openai_client
    if _openai_client is None:
        load_dotenv()
        api_key = os.getenv("OPENAI_API_KEY")
        _openai_client = OpenAI(api_key=api_key) if api_key else OpenAI()
    return _openai_client


def get_response(model: str, prompt: str) -> str:
    """Envía un prompt de texto a un modelo de OpenAI y devuelve su respuesta."""
    response = _get_openai_client().responses.create(model=model, input=prompt)
    return response.output_text


def image_openai_call(
    model_name: str,
    prompt: str,
    media_type: str,
    b64: str,
) -> str:
    """Envía un prompt y una imagen a OpenAI y devuelve el texto de respuesta."""
    data_url = f"data:{media_type};base64,{b64}"
    response = _get_openai_client().responses.create(
        model=model_name,
        input=[
            {
                "role": "user",
                "content": [
                    {"type": "input_text", "text": prompt},
                    {"type": "input_image", "image_url": data_url},
                ],
            }
        ],
    )
    return (response.output_text or "").strip()


def load_and_prepare_data(csv_path: str) -> pd.DataFrame:
    """Carga un CSV y deriva año, trimestre y mes cuando existe la columna date."""
    df = pd.read_csv(csv_path)
    if "date" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["quarter"] = df["date"].dt.quarter
        df["month"] = df["date"].dt.month
        df["year"] = df["date"].dt.year
    return df


def make_schema_text(df: pd.DataFrame) -> str:
    """Devuelve los nombres y tipos de las columnas de un DataFrame."""
    return "\n".join(f"- {column}: {dtype}" for column, dtype in df.dtypes.items())


def ensure_execute_python_tags(text: str) -> str:
    """Envuelve código Python con etiquetas execute_python si aún no las tiene."""
    text = text.strip()
    text = re.sub(r"^```(?:python)?\s*|\s*```$", "", text).strip()
    if "<execute_python>" not in text:
        text = f"<execute_python>\n{text}\n</execute_python>"
    return text


def encode_image_b64(path: str) -> tuple[str, str]:
    """Devuelve el tipo MIME y la imagen codificada en Base64."""
    mime, _ = mimetypes.guess_type(path)
    with open(path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("utf-8")
    return mime or "image/png", encoded


def print_html(
    content: Any,
    title: str | None = None,
    is_image: bool = False,
    dark: bool = True,
) -> None:
    """Muestra texto, tablas o imágenes en una tarjeta HTML de tema claro u oscuro."""
    if is_image and isinstance(content, str):
        media_type, encoded = encode_image_b64(content)
        rendered = (
            f'<img src="data:{media_type};base64,{encoded}" alt="Imagen" '
            'style="max-width:100%; height:auto; border-radius:8px;">'
        )
    elif isinstance(content, pd.DataFrame):
        rendered = content.to_html(
            classes="pretty-table", index=False, border=0, escape=False
        )
    elif isinstance(content, pd.Series):
        rendered = content.to_frame().to_html(
            classes="pretty-table", border=0, escape=False
        )
    else:
        rendered = f"<pre><code>{escape(str(content))}</code></pre>"

    colors = (
        {
            "background": "#111827",
            "text": "#f9fafb",
            "code_background": "#0b1220",
            "code_text": "#e5e7eb",
            "border": "#374151",
            "table_header": "#1f2937",
        }
        if dark
        else {
            "background": "#fff",
            "text": "#111",
            "code_background": "#f3f4f6",
            "code_text": "#111",
            "border": "#e5e7eb",
            "table_header": "#f9fafb",
        }
    )
    css = f"""
    <style>
    .pretty-card {{
      font-family: ui-sans-serif, system-ui;
      border: 2px solid transparent;
      border-radius: 14px;
      padding: 14px 16px;
      margin: 10px 0;
      background: linear-gradient({colors["background"]}, {colors["background"]}) padding-box,
                  linear-gradient(135deg, #3b82f6, #9333ea) border-box;
      color: {colors["text"]};
      box-shadow: 0 4px 12px rgba(0,0,0,.18);
    }}
    .pretty-title {{ font-weight: 700; margin-bottom: 8px; font-size: 14px; }}
    .pretty-card pre, .pretty-card code {{
      background: {colors["code_background"]};
      color: {colors["code_text"]};
      padding: 8px;
      border-radius: 8px;
      display: block;
      overflow-x: auto;
      font-size: 13px;
      white-space: pre-wrap;
    }}
    .pretty-card img {{ max-width: 100%; height: auto; border-radius: 8px; }}
    .pretty-card table.pretty-table {{
      border-collapse: collapse;
      width: 100%;
      font-size: 13px;
      color: {colors["text"]};
    }}
    .pretty-card table.pretty-table th, .pretty-card table.pretty-table td {{
      border: 1px solid {colors["border"]};
      padding: 6px 8px;
      text-align: left;
    }}
    .pretty-card table.pretty-table th {{
      background: {colors["table_header"]};
      font-weight: 600;
    }}
    </style>
    """
    title_html = (
        f'<div class="pretty-title">{escape(title)}</div>' if title else ""
    )
    display(HTML(f'{css}<div class="pretty-card">{title_html}{rendered}</div>'))


def show_output(
    title: str,
    content: Any,
    background: str = "#f0f0f0",
    text_color: str = "#000000",
) -> None:
    """Muestra contenido dentro de una tarjeta HTML con colores personalizables."""
    html = f"""
    <div style="
        border: 1px solid #ccc;
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 15px;
        background-color: {escape(background)};
        color: {escape(text_color)};
    ">
        <h3 style="margin-top: 0;">{escape(title)}</h3>
        <pre style="
            white-space: pre-wrap;
            font-family: monospace;
            font-size: 14px;
        ">{escape(str(content))}</pre>
    </div>
    """
    display(HTML(html))


def create_transactions_db(
    db_name: str = "products.db",
    n_products: int = 100,
    n_txns_per_product: int = 50,
) -> None:
    """Crea una base SQLite con eventos de inventario, ventas y precios."""
    conn = sqlite3.connect(db_name)
    cur = conn.cursor()
    cur.execute("DROP TABLE IF EXISTS transactions")
    cur.execute(
        """
        CREATE TABLE transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            product_id INTEGER NOT NULL,
            product_name TEXT NOT NULL,
            brand TEXT NOT NULL,
            category TEXT NOT NULL,
            color TEXT NOT NULL,
            action TEXT NOT NULL,
            qty_delta INTEGER DEFAULT 0,
            unit_price REAL,
            notes TEXT,
            ts DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """
    )

    brands = ["Nike", "Adidas", "Puma", "Reebok", "New Balance"]
    categories = ["shoes", "hoodie", "t-shirt", "hat", "backpack"]
    colors = ["black", "white", "red", "blue", "green"]
    rng = random.Random(42)

    product_catalog = []
    for product_id in range(1, n_products + 1):
        name = f"{rng.choice(brands)} {rng.choice(categories)}"
        brand = name.split()[0]
        category = name.split()[1]
        color = rng.choice(colors)
        base_price = round(rng.uniform(20.0, 150.0), 2)
        product_catalog.append(
            (product_id, name, brand, category, color, base_price)
        )

    for product_id, name, brand, category, color, base_price in product_catalog:
        initial_stock = rng.randint(5, 50)
        current_price = base_price
        cur.execute(
            """
            INSERT INTO transactions (
                product_id, product_name, brand, category, color,
                action, qty_delta, unit_price, notes
            ) VALUES (?, ?, ?, ?, ?, 'insert', ?, ?, ?)
            """,
            (
                product_id,
                name,
                brand,
                category,
                color,
                initial_stock,
                current_price,
                f"Inventario inicial={initial_stock}, precio={current_price}",
            ),
        )

        for _ in range(n_txns_per_product - 1):
            event_type = rng.choices(
                ["restock", "sale", "price_update"],
                weights=[0.25, 0.6, 0.15],
                k=1,
            )[0]
            if event_type == "restock":
                quantity = rng.randint(1, 25)
                cur.execute(
                    """
                    INSERT INTO transactions (
                        product_id, product_name, brand, category, color,
                        action, qty_delta, unit_price, notes
                    ) VALUES (?, ?, ?, ?, ?, 'restock', ?, NULL, ?)
                    """,
                    (
                        product_id,
                        name,
                        brand,
                        category,
                        color,
                        quantity,
                        f"Reabastecimiento +{quantity} unidades",
                    ),
                )
            elif event_type == "sale":
                quantity = -rng.randint(1, 10)
                cur.execute(
                    """
                    INSERT INTO transactions (
                        product_id, product_name, brand, category, color,
                        action, qty_delta, unit_price, notes
                    ) VALUES (?, ?, ?, ?, ?, 'sale', ?, ?, ?)
                    """,
                    (
                        product_id,
                        name,
                        brand,
                        category,
                        color,
                        quantity,
                        current_price,
                        f"Venta de {-quantity} unidades a {current_price}",
                    ),
                )
            else:
                delta = round(rng.uniform(-5.0, 5.0), 2)
                current_price = max(1.0, round(current_price + delta, 2))
                cur.execute(
                    """
                    INSERT INTO transactions (
                        product_id, product_name, brand, category, color,
                        action, qty_delta, unit_price, notes
                    ) VALUES (?, ?, ?, ?, ?, 'price_update', 0, ?, ?)
                    """,
                    (
                        product_id,
                        name,
                        brand,
                        category,
                        color,
                        current_price,
                        f"Precio actualizado a {current_price}",
                    ),
                )

    conn.commit()
    conn.close()
    print(
        f"Se creó la base de datos SQLite '{db_name}' con una tabla "
        "de eventos llamada 'transactions'."
    )


def get_schema(db_path: str) -> str:
    """Devuelve el nombre y las columnas de la tabla transactions."""
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute("PRAGMA table_info(transactions)").fetchall()
    finally:
        conn.close()
    columns = "\n".join(f"{row[1]} ({row[2]})" for row in rows)
    return f"Nombre de tabla: transactions\n{columns}"


def execute_sql(query: str, db_path: str) -> pd.DataFrame:
    """Ejecuta una consulta SQL sobre la base indicada y devuelve un DataFrame."""
    query = query.strip().removeprefix("```sql").removesuffix("```").strip()
    conn = sqlite3.connect(db_path)
    try:
        return pd.read_sql_query(query, conn)
    except Exception as error:
        return pd.DataFrame({"error": [str(error)]})
    finally:
        conn.close()
