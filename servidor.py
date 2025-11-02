import socket


def calcular_imc(peso, altura):
    """
    Calcula el Índice de Masa Corporal (IMC) usando la fórmula:

        IMC = peso / (altura ** 2)

    Parámetros:
    peso (float): peso en kilogramos.
    altura (float): altura en metros.

    Retorna:
    float: valor calculado del IMC.
    """
    return peso / (altura ** 2)


def iniciar_servidor():
    """
    Inicia un servidor TCP que escucha conexiones entrantes en el puerto 5000.
    El servidor espera recibir datos del cliente en el formato "sexo,edad,altura,peso".
    Luego calcula el IMC y envía la respuesta al cliente antes de cerrar la conexión.
    """
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind(('0.0.0.0', 5000))
    servidor.listen()

    print("Servidor TCP IMC escuchando...")

    while True:
        cliente, direccion = servidor.accept()
        print(f"Conexión de {direccion}")
        datos = cliente.recv(1024).decode()
        # Datos esperados: sexo,edad,altura,peso separados por coma
        sexo, edad, altura, peso = datos.split(',')
        altura = float(altura)
        peso = float(peso)

        imc = calcular_imc(peso, altura)

        respuesta = f"IMC calculado: {imc:.2f}"
        cliente.send(respuesta.encode())
        cliente.close()


if __name__ == "__main__":
    """
    Punto de entrada del programa.
    Llama a la función iniciar_servidor para comenzar a escuchar conexiones.
    """
    iniciar_servidor()

