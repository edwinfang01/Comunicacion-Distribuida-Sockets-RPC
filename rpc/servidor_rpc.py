from xmlrpc.server import SimpleXMLRPCServer

# Función que será llamada remotamente
def calcular_cuadrado(n):
    print(f"Ejecutando petición RPC para el número: {n}")
    return n * n

def iniciar_servidor_rpc():
    servidor = SimpleXMLRPCServer(("localhost", 8000))
    print("Servidor RPC escuchando en el puerto 8000...")
    
    # Registrar la función para que sea accesible remotamente
    servidor.register_function(calcular_cuadrado, "cuadrado")
    servidor.serve_forever()

if __name__ == "__main__":
    iniciar_servidor_rpc()