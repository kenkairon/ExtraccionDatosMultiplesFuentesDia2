import pandas as pd
import sqlite3
import json
from pathlib import Path

DATA_DIR = Path("data")

def cargar_csv():
    return pd.read_csv(DATA_DIR / "ventas.csv")

def cargar_excel_ventas():
    return pd.read_excel(DATA_DIR / "datos.xlsx", sheet_name="Ventas")

def cargar_excel_clientes():
    return pd.read_excel(DATA_DIR / "datos.xlsx", sheet_name="Clientes")

def cargar_json():
    with open(DATA_DIR / "productos.json", encoding="utf-8") as f:
        data = json.load(f)
    return pd.DataFrame(data)

def cargar_sqlite():
    conn = sqlite3.connect(DATA_DIR / "ventas.db")
    df = pd.read_sql("SELECT * FROM pedidos", conn)
    conn.close()
    return df
