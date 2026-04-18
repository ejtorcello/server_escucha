import sqlite3

from datetime import datetime

DB_Name = "chat.db"

def init_db(): 
    """Crear o Inicializar db si ya existe""" 
    try:
        conn= sqlite3.connect(DB_Name)
        cursor=conn.cursor()

        cursor.execute('''CREATE TABLE IF NOT EXISTS mensajes (
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                    contenido TEXT ,
                    fecha_envio TEXT NOT NULL, 
                   ip_cliente TEXT NOT NULL  )''')
        conn.commit()
        conn.close()
    
    except Exception as e: print("Error al inicializar la base de datos:", e)
   
def guardar_mensaje(contenido, ip_cliente): 
    """Guardar mensaje en la base de datos""" 
    try:
        conn= sqlite3.connect(DB_Name)
        cursor=conn.cursor() 

        fecha_envio = datetime.now().isoformat()
        
        
        cursor.execute("INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)", 
                       (contenido, fecha_envio, ip_cliente))
        conn.commit()
        conn.close()
        return fecha_envio
    except Exception as e: print("Error al guardar mensaje:", e)
    
def obtener_mensajes():
 try:
    conn = sqlite3.connect(DB_Name)
    cursor = conn.cursor()  
    cursor.execute("SELECT contenido, fecha_envio, ip_cliente FROM mensajes")
    mensajes = cursor.fetchall()            
    conn.close()

    for contenido, fecha , ip in mensajes:
        print(f"[{fecha}] {ip}: {contenido}")
 except Exception as e: print("Error al obtener mensajes:", e)