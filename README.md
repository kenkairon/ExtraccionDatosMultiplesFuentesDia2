## **Ejercicio**: Extracción desde múltiples fuentes heterogéneas
Ejercicio práctico para aplicar los conceptos aprendidos.

Crear datos de ejemplo en diferentes formatos:
| Autor            | Fecha        | Día |
|------------------|--------------|----------|
| **Carlos Vásquez** |14 Noviembre 2025 | 2|

##  Crear entorno virtual
```sh
python -m venv analisis_datos_env
```

##  Activar entorno
analisis_datos_env\Scripts\activate

## Instalar las dependencia en el entorno virtual
- pandas
- openpyxl 
- requests

```bash
pip install pandas openpyxl requests tabulate
```
## Actualizar 
```bash
python.exe -m pip install --upgrade pip
```
## Respaldo de la instalación
```bash
pip freeze > requeriments.txt
```

## Estructura 

```klotin
proyecto/
│
├── data/                    # Carpeta donde se guardan CSV, Excel, JSON, SQLite
│   ├── ventas.csv
│   ├── datos.xlsx
│   ├── productos.json
│   └── ventas.db
│
├── create_data.py          # Código para CREAR datos
├── load_data.py            # Código para CARGAR datos desde varias fuentes
├── api_simulada.py         # Simular API o consumir API real
└── main.py                 # Ejecuta todo junto si quieres

```


## ✅ create_data.py (Crear datos de ejemplo en diferentes formatos:)

```python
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

```
## ✅ load_data.py (Cargar los Datos)

```python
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


```
##  ✅ api_simulada.py
```python
import pandas as pd

def obtener_api_simulada():
    api_response = {
        'status': 'success',
        'data': [
            {'id': 201, 'producto': 'Webcam', 'stock': 15},
            {'id': 202, 'producto': 'Micrófono', 'stock': 8}
        ]
    }
    return pd.DataFrame(api_response['data'])


```

## ✅ main.py ( Al ejecutar este archivo se expresarán los Resultados)

```python
from create_data import (
    crear_csv, crear_excel, crear_json, crear_sqlite
)
from load_data import (
    cargar_csv, cargar_excel_ventas, cargar_excel_clientes,
    cargar_json, cargar_sqlite
)
from api_simulada import obtener_api_simulada

def main():

    # ---- CREAR ----
    ventas_or = crear_csv()
    clientes_or = crear_excel(ventas_or)
    productos_or = crear_json()
    pedidos_or = crear_sqlite()

    print("Archivos creados en /data\n")

    # ---- CARGAR ----
    df_csv = cargar_csv()
    df_excel_ventas = cargar_excel_ventas()
    df_excel_clientes = cargar_excel_clientes()
    df_json = cargar_json()
    df_sql = cargar_sqlite()
    df_api = obtener_api_simulada()

    # ---- MOSTRAR ----
    print("CSV:\n", df_csv.head(), "\n")
    print("Excel - Ventas:\n", df_excel_ventas.head(), "\n")
    print("Excel - Clientes:\n", df_excel_clientes.head(), "\n")
    print("JSON:\n", df_json.head(), "\n")
    print("SQLite:\n", df_sql.head(), "\n")
    print("API simulada:\n", df_api.head(), "\n")

if __name__ == "__main__":
    main()


```

## Ejecutar 
```bash
python main.py

```
### Si lo vas a utilizar y vez que no tienes el entorno analisis_datos_env o entorno virtual, puedes instalar las dependencias desde el respaldo para que funcione todo correctamente   

```sh
pip install -r requirements.txt
```

