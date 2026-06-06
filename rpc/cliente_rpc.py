import xmlrpc.client

def iniciar_cliente_rpc():
    # Conectar con el servidor RPC
    servidor = xmlrpc.client.ServerProxy("http://localhost:8000/")
    
    try:
        numero = int(input("Ingrese un número entero para calcular su cuadrado vía RPC: "))
        # Llamada a la función remota como si fuera local
        resultado = servidor.cuadrado(numero)
        print(f"El servidor RPC calculó el cuadrado: {resultado}")
    except Exception as e:
        print(f"Error en la comunicación RPC: {e}")

if __name__ == "__main__":
    iniciar_cliente_rpc()