import socket

HOST = '127.0.0.1'
PORT = 5000

def main():
    print("=== Calculadora Cliente-Servidor ===")

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f"Conectado al servidor {HOST}:{PORT}\n")

        while True:
            # Pedir datos al usuario
            num1 = input("Número 1: ")
            operacion = input("Operación (+, -, *, /): ")
            num2 = input("Número 2: ")

            # Armar mensaje en el formato correcto
            mensaje = f"{num1} {operacion} {num2}"

            # Enviar al servidor
            s.sendall(mensaje.encode('utf-8'))

            # Recibir y mostrar la respuesta
            respuesta = s.recv(1024).decode('utf-8')
            print(f"Resultado: {respuesta}\n")

            # Preguntar si desea continuar
            continuar = input("¿Hacer otra operación? (s/n): ").strip().lower()
            if continuar != 's':
                print("¡Hasta luego!")
                break

if __name__ == '__main__':
    main()
