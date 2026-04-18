import socket

host= "127.0.0.1"
port=5000

def iniciar_cliente():
    """al declarar la variable client se crea un socket 
    y se accede a el con el nombre de variable""" 

    try: 
        client=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        """aqui al comando connect le pasamos las variables previamente cargadas con ip y puerto"""
        client.connect((host,port))
        
        print("Conectado al servidor, escriba 'éxito' para salir")
        
        while True:
            mensaje=input("Mensaje: ")

            if mensaje.lower() == "exito" or mensaje.lower() == "éxito":   
             print("Cerrando conexión...")
             break
            if mensaje=="":
                print("No se puede enviar un mensaje vacío.")
                continue
            
            #aqui  "mensaje" se codifica en bytes utf8 la aplicarsele ".encode()" y la secuencia
            #  de bytes resultante delega a la capa de transporte mediante el comando ".sendall"
            client.sendall(mensaje.encode())  
            # Aqui tenemos el proceso inverso, convertir en texto lo que nos responde el servidor
            #  hasta una longitud de 1024 bytes mediante " .decode()""
            respuesta = client.recv(1024).decode()
            print("Servidor:", respuesta)

        client.close()
    except Exception as e: print("Error:", e)
if __name__ == "__main__":    iniciar_cliente()