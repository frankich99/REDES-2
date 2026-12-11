# ClienteTCP.py
# Laboratorio 01 - Redes de Computadoras 2 (UNSAAC)
# Cliente TCP que envía texto en minúsculas y recibe la respuesta en mayúsculas

from socket import *
import sys

# Inicializar variables
# Si se desea conectar a otra máquina en la red local, cambiar '127.0.0.1' por su IP (ej. '192.168.1.36')
# O bien pasar la IP como argumento en la terminal: python3 ClienteTCP.py 192.168.1.36
idServidor = sys.argv[1] if len(sys.argv) > 1 else '127.0.0.1'
puertoServidor = 65432

print(f"Conectando al servidor en {idServidor}:{puertoServidor}...")

# Crear socket TCP para comunicarse con el servidor
# AF_INET = IPv4, SOCK_STREAM = TCP
socketCliente = socket(AF_INET, SOCK_STREAM)

try:
    # Iniciar conexión TCP hacia el servidor, indicando la tupla (IP, puerto)
    socketCliente.connect((idServidor, puertoServidor))
    print("[+] Conexión establecida con éxito.")

    # Obtener alguna entrada desde el teclado del usuario
    mensaje = input("Entrar una sentencia en minúsculas: ")

    # Enviar el string a través del socket del cliente codificado en bytes
    socketCliente.send(mensaje.encode())

    # ¡El cliente se queda en espera!
    # Leer desde su socket, los datos son colocados en la variable mensajeModificado
    mensajeModificado = socketCliente.recv(1024)

    # Imprimir string recibido
    print(f"Desde el servidor: {mensajeModificado.decode()}")

except ConnectionRefusedError:
    print(f"[!] Error: No se pudo conectar con {idServidor}:{puertoServidor}. Asegúrate de que el servidor esté corriendo.")
except Exception as e:
    print(f"[!] Ocurrió un error: {e}")
finally:
    # Cerrar socket
    socketCliente.close()
    print("Socket del cliente cerrado.")
