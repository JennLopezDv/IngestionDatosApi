import requests
import sqlite3
import pandas as pd
from datetime import datetime
import os

# 1. Extracción desde API.
API_URL = "https://jsonplaceholder.typicode.com/users"

def extraer_datos(url):
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else: 
        raise Exception(f"Error al conectar la API: {response.status_code}")
    


# 2. Almacenamiento (SQLite).
def guardar_en_db(datos):
    os.makedirs("src/db", exist_ok=True)
    conn = sqlite3.connect("src/db/ingestion.db")
    cursor = conn.cursor()
    
    #Crear tabla
    cursor.execute('''
        create table if not exists usuarios (
            id integer primary key,
            nombre text,
            usuario text,
            email text
        )      
        
    ''')
    cursor.execute("delete from usuarios")
    
    #Insertar datos
    for item in datos:
        cursor.execute('''
            insert or replace into usuarios(id, nombre, usuario, email)
            values (?, ?, ?, ?)      
        ''', (item['id'], item['name'], item['username'], item['email'])        
        )
        
    conn.commit()
    conn.close()
    
    
# 3. Archivos de evidencia:
    # 3.1 Excel/CSV con Pandas.
def generar_excel():
    os.makedirs("src/xlsx", exist_ok=True)
    conn = sqlite3.connect("src/db/ingestion.db")
    df_db = pd.read_sql_query("select * from usuarios", conn)
    conn.close()
    df_db.to_excel("src/xlsx/ingestion.xlsx", index=False)
    print("Archivo Excel generado en src/xlsx/ingestion.xlsx")

    # 3.2 Archivo de auditoria.
def generar_auditoria(datos_api):
    os.makedirs("src/static/auditoria", exist_ok=True)
    conn = sqlite3.connect("src/db/ingestion.db")
    df_db = pd.read_sql_query("SELECT * FROM usuarios", conn)
    conn.close()

    total_api = len(datos_api)
    total_db  = len(df_db)
    ids_api   = set(item['id'] for item in datos_api)
    ids_db    = set(df_db['id'].tolist())
    faltantes = ids_api - ids_db

    with open("src/static/auditoria/ingestion.txt", "w", encoding="utf-8") as f:
        f.write(f"REPORTE DE AUDITORÍA — {datetime.now()}\n")
        f.write("=" * 50 + "\n")
        f.write(f"Registros extraídos del API : {total_api}\n")
        f.write(f"Registros en base de datos  : {total_db}\n")
        f.write(f"Diferencia                  : {total_api - total_db}\n")
        f.write(f"IDs faltantes en DB         : {faltantes if faltantes else 'Ninguno'}\n")
        f.write(f"Integridad                  : {'OK' if total_api == total_db else 'REVISAR'}\n")

    
    
    # Ejecución
if __name__ == "__main__":
    datos = extraer_datos(API_URL)
    print(f"{len(datos)} registros extraídos del API.")
    guardar_en_db(datos)
    generar_excel()
    generar_auditoria(datos)