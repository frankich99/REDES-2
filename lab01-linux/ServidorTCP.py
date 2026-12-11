# ServidorTCP.py
# Laboratorio 01 - Redes de Computadoras 2 (UNSAAC)
# Servicio: CAMBIAR MENSAJE EN MINUSCULAS A MENSAJE EN MAYUSCULAS

from socket import *
import sys

# Inicializar variables
puertoServidor = 65432

# Crear socket de escucha (o de bienvenida)
# AF_INET indica dirección IPv4, SOCK_STREAM indica protocolo TCP
socketServidor = socket(AF_INET, SOCK_STREAM)

# Opciones de socket para evitar el error "Address already in use":
# SO_REUSEADDR permite reutilizar sockets en estado TIME_WAIT inmediatamente al reiniciar
socketServidor.setsockopt(SOL_SOCKET, SO_REUSEADDR, 1)

# SO_REUSEPORT (disponible en Linux) permite reutilizar el puerto sin bloqueos
try:
    socketServidor.setsockopt(SOL_SOCKET, SO_REUSEPORT, 1)
except (AttributeError, OSError):
    pass

try:
    # Asociar nro. puerto del servidor con el socket
    # '' indica que escuchará en todas las interfaces de red disponibles (0.0.0.0)
    socketServidor.bind(('', puertoServidor))
except OSError as e:
    if e.errno == 98: # Address already in use
        print(f"\n[!] Error: El puerto {puertoServidor} ya está siendo utilizado por otro proceso.")
        print("[*] Posibles causas:")
        print("    1. Ya tienes una terminal con el Servidor corriendo.")
        print("    2. Un proceso anterior no se cerró completamente.")
        print(f"\n[*] Para liberar el puerto ejecuta en tu terminal:")
        print(f"    fuser -k {puertoServidor}/tcp\n")
    else:
        print(f"\n[!] Error al enlazar el puerto: {e}\n")
    sys.exit(1)

# Servidor se queda escuchando por peticiones de conexión TCP
# (con un máximo de conexiones en cola de 2)
socketServidor.listen(2)

print("=" * 60)
print(f" Servidor TCP listo y escuchando en el puerto {puertoServidor}")
print(" Presiona Ctrl + C en esta terminal para detener el servidor.")
print("=" * 60)

# Lazo 'eterno' para atender clientes
try:
    while True:
        # El servidor espera en el método accept() por peticiones entrantes.
        # Se bloquea hasta que un cliente se conecta.
        socketConexion, addr = socketServidor.accept()
        print(f"\n[+] Conexión establecida desde: {addr[0]}:{addr[1]}")

        # Leer bytes desde el socket del cliente (buffer de 1024 bytes) y decodificar a string
        sentencia = socketConexion.recv(1024).decode()
        print(f"[*] Mensaje recibido: '{sentencia}'")

        # Capitalizar la sentencia (convertir a mayúsculas)
        sentenciaCapitalizada = sentencia.upper()

        # Enviar sentencia modificada de regreso al cliente codificada en bytes
        socketConexion.send(sentenciaCapitalizada.encode())
        print(f"[*] Mensaje enviado de regreso: '{sentenciaCapitalizada}'")

        # Cerrar la conexión dedicada a este cliente (el socket de escucha sigue abierto)
        socketConexion.close()
        print(f"[-] Conexión con {addr[0]}:{addr[1]} finalizada con éxito.")

except KeyboardInterrupt:
    print("\n[!] Servidor detenido por el usuario (Ctrl + C).")
finally:
    socketServidor.close()
    print("[!] Socket del servidor cerrado correctamente.")
