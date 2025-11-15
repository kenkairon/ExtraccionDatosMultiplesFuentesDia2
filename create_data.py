import pandas as pd
import sqlite3
import json
from pathlib import Path

DATA_DIR = Path("data")
DATA_DIR.mkdir(exist_ok=True)

def crear_csv():
    df = pd.DataFrame({
        'id_venta': range(1, 6),
        'producto': ['Laptop', 'Mouse', 'Teclado', 'Monitor', 'Audífonos'],
        'precio': [1200, 25, 80, 300, 150]
    })
    df.to_csv(DATA_DIR / "ventas.csv", index=False)
    return df

def crear_excel(ventas_df):
    clientes = pd.DataFrame({
        'id_cliente': [1, 2, 3],
        'nombre': ['Ana', 'Carlos', 'María'],
        'ciudad': ['Madrid', 'Barcelona', 'Valencia']
    })

    with pd.ExcelWriter(DATA_DIR / "datos.xlsx") as writer:
        ventas_df.to_excel(writer, sheet_name="Ventas", index=False)
        clientes.to_excel(writer, sheet_name="Clientes", index=False)

    return clientes

def crear_json():
    productos = [
        {'id': 101, 'nombre': 'Laptop', 'categoria': 'Electrónica'},
        {'id': 102, 'nombre': 'Mouse', 'categoria': 'Accesorios'}
    ]

    with open(DATA_DIR / "productos.json", "w", encoding="utf-8") as f:
        json.dump(productos, f, ensure_ascii=False, indent=2)

    return productos

def crear_sqlite():
    pedidos = pd.DataFrame({
        'id_pedido': [1, 2, 3],
        'id_cliente': [1, 2, 1],
        'fecha': ['2024-01-15', '2024-01-16', '2024-01-17'],
        'total': [1225, 25, 380]
    })

    conn = sqlite3.connect(DATA_DIR / "ventas.db")
    pedidos.to_sql("pedidos", conn, index=False, if_exists="replace")
    conn.close()

    return pedidos
