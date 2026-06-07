import socket
import threading

HOST = '127.0.0.1'
PORT = 5000

def calcular(mensaje):
    """Recibe el mensaje, lo procesa y devuelve el resultado como string."""
    partes = mensaje.strip().split()

    if len(partes) != 3:
        return "ERROR: Formato inválido. Usa: NUMERO1 OPERACION NUMERO2"

    try:
        num1 = float(partes[0])
        operacion = partes[1]
        num2 = float(partes[2])
    except ValueError:
        return "ERROR: Los números no son válidos"

    if operacion == '+':
        resultado = num1 + num2
    elif operacion == '-':
        resultado = num1 - num2
    elif operacion == '*':
        resultado = num1 * num2
    elif operacion == '/':
        if num2 == 0:
            return "ERROR: División entre cero no permitida"
        resultado = num1 / num2
    else:
        return f"ERROR: Operación '{operacion}' no reconocida. Usa +, -, *, /"

    return str(resultado)


def manejar_cliente(conn, addr):
    """Función que corre en un hilo separado para cada cliente."""
    print(f"[+] Cliente conectado: {addr}")
    with conn:
        while True:
            datos = conn.recv(1024)
            if not datos:
                break  # El cliente cerró la conexión

            mensaje = datos.decode('utf-8')
            print(f"[{addr}] Recibido: {mensaje}")

            respuesta = calcular(mensaje)
            print(f"[{addr}] Resultado: {respuesta}")

            conn.sendall(respuesta.encode('utf-8'))

    print(f"[-] Cliente desconectado: {addr}")


def iniciar_servidor():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        s.bind((HOST, PORT))
        s.listen()
        print(f"Servidor escuchando en {HOST}:{PORT} ...")

        while True:
            conn, addr = s.accept()
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
            hilo.daemon = True
            hilo.start()


if __name__ == '__main__':
    iniciar_servidor()
