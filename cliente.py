import socket



def solicitar_datos():
    """
    Solicita al usuario ingresar datos personales necesarios para el cálculo del IMC:
    sexo, edad, altura y peso.

    Retorna:
    str: cadena formateada con los datos separados por coma en el orden:
         sexo,edad,altura,peso
    """
    sexo = input("Ingrese sexo (M/F): ")
    edad = input("Ingrese edad: ")
    altura = input("Ingrese altura en metros (ejemplo 1.75): ")
    peso = input("Ingrese peso en kilogramos: ")
    return f"{sexo},{edad},{altura},{peso}"


def iniciar_cliente():
    """
    Crea un socket TCP cliente que se conecta a un servidor en la IP y puerto especificados.
    Luego solicita los datos del usuario, los envía al servidor, y recibe la respuesta
    con el IMC calculado, que finalmente imprime.

    Cambiar la IP dentro de cliente.connect() por la IP real donde está corriendo el servidor.
    """
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect(('192.168.128.11', 5000))  # Cambiar por IP real del servidor

    datos = solicitar_datos()
    cliente.send(datos.encode())

    respuesta = cliente.recv(1024).decode()
    print("Respuesta del servidor:", respuesta)

    cliente.close()


if __name__ == "__main__":
    """
    Punto de entrada del programa.
    Ejecuta la función iniciar_cliente para realizar la conexión y solicitud de datos.
    """
    iniciar_cliente()
