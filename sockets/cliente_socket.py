import socket

def iniciar_cliente():
    # Crear socket y conectar al puerto del servidor
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(('localhost', 65432))

    try:
        mensaje = "Hola Servidor, soy el Cliente de Edwin"
        print(f"Enviando: {mensaje}")
        cliente.sendall(mensaje.encode('utf-8'))

        # Esperar respuesta
        datos = cliente.recv(1024)
        print(f"Respuesta del servidor: {datos.decode('utf-8')}")
    finally:
        cliente.close()

if __name__ == "__main__":
    iniciar_cliente()