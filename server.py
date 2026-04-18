import socket
import threading

from database import init_db, guardar_mensaje, obtener_mensajes

HOST = "127.0.0.1"
PORT = 5000
servidor_activo = True
def iniciar_socket():
    global servidor_activo

    try:
        
        server=socket.socket(socket.AF_INET, socket.SOCK_STREAM)

        #reutilizar puerto:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        #esta linea de timeout me permite controlar mas adelante la existencia del server, 
        # sino se extingue solo queda en el limbo
        server.settimeout(3) 

        server.bind((HOST, PORT))
        server.listen(5)
        print(f"Servidor escuchando en {HOST}:{PORT}")

        return server
    except Exception as e: print("Error al iniciar el servidor:", e)   
    return None 

def manejar_cliente(client_socket, addr):
    """recibir y procesar msj"""
    ip_cliente = addr[0] # esto obtiene la ip de la tupla [ip, puerto] .
    global servidor_activo
    try:

        while True:
            data = client_socket.recv(1024)
            if not data: 
                break
            mensaje = data.decode()
            print(f"[{ip_cliente}] {mensaje}  ")
            if servidor_activo==False: # Esta variable permite apagar el servidor y este se termina por timeout.
                
                break   

            #guardar en DB
            fecha = guardar_mensaje(mensaje, ip_cliente)
            if fecha: 
                respuesta = f"Mensaje recibido en {fecha}"
            else: 
                respuesta = "Error al guardar el mensaje"

            client_socket.sendall(respuesta.encode())# se codifica la respuesta completa a bytes y "sendall" la manda al cliente
    except Exception as e:
        print(f"Error al manejar cliente {ip_cliente}:", e) 
    finally:
        client_socket.close()
        print(f"Conexión cerrada con {ip_cliente}")

def aceptar_conexiones(server):
    global servidor_activo
    """aceptar conexiones entrantes"""
    while True:
        try:
            client_socket, addr = server.accept() # "accept" inicia el servidor y se pone a la escucha.
                                                    #   Como es bloqueante uso otro hilo para control y lo conecto con una variable global-
            print(f"Cliente conectado: {addr}")
            manejar_cliente(client_socket, addr)# se llama a la funcion y se le proveen los parametros de conexion de ese cliente
            

        
            

        
        
                
        except socket.timeout:
                if servidor_activo==False:
                    server.close()
                    break
                continue
        except Exception as e:
            print("Error al aceptar conexiones:", e)
            server.close()
            
            break

def control_servidor(): 
    while True:
        comando = input("Ingrese 'historial' para ver mensajes guardados 'éxito' para detener el servidor: ")
        if comando.lower() == "historial":
            obtener_mensajes()
            
        if comando.lower() == "exito" or comando.lower() == "éxito":
            global servidor_activo
            servidor_activo = False
           
            print("Deteniendo el servidor...")

            break 

if __name__ == "__main__":
    init_db()
    threading.Thread(target=control_servidor).start()# Hilo paralelo de control que permite interactuar desde consola-
    server = iniciar_socket()
    aceptar_conexiones(server)