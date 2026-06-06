import socket

def iniciar_servidor():
    # Crear un socket TCP/IP
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Vincular el socket al puerto 65432 en localhost
    servidor.bind(('localhost', 65432))
    servidor.listen(1)
    print("Servidor de Sockets esperando conexión en el puerto 65432...")

    while True:
        conexion, direccion = servidor.accept()
        try:
            print(f"Conectado con: {direccion}")
            # Leer mensaje del cliente
            mensaje = conexion.recv(1024).decode('utf-8')
            print(f"Mensaje recibido del cliente: {mensaje}")
            
            # Enviar confirmación
            respuesta = "Mensaje recibido correctamente. ¡Gracias!"
            conexion.sendall(respuesta.encode('utf-8'))
        finally:
            conexion.close()

if __name__ == "__main__":
    iniciar_servidor()