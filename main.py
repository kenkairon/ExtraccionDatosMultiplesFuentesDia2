from create_data import (
    crear_csv, crear_excel, crear_json, crear_sqlite
)
from load_data import (
    cargar_csv, cargar_excel_ventas, cargar_excel_clientes,
    cargar_json, cargar_sqlite
)
from api_simulada import obtener_api_simulada
from tabulate import tabulate

def mostrar_tabla(df, titulo):
    print("=" * 60)
    print(titulo)
    print("=" * 60)
    print(tabulate(df, headers='keys', tablefmt='rounded_grid', showindex=False))
    print("\n")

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

  # ---- MOSTRAR CON TABULATE ----
    mostrar_tabla(df_csv, "CSV - Ventas")
    mostrar_tabla(df_excel_ventas, "Excel - Ventas")
    mostrar_tabla(df_excel_clientes, "Excel - Clientes")
    mostrar_tabla(df_json, "JSON - Productos")
    mostrar_tabla(df_sql, "SQLite - Pedidos")
    mostrar_tabla(df_api, "API Simulada")

if __name__ == "__main__":
    main()
