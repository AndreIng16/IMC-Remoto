# Proyecto TCP: Cálculo Remoto de IMC
#Adrian Ariza Tapia
#Carlos Andres Suarez
#Sebastian Mendoza Medina
## Descripción
Este proyecto implementa una aplicación cliente-servidor que calcula el Índice de Masa Corporal (IMC) de manera remota usando sockets TCP. El cliente envía los datos (sexo, edad, altura, peso) y el servidor calcula y responde con el IMC.

## Estructura
- servidor.py: Programa servidor TCP que escucha conexiones y calcula el IMC.
- cliente.py: Programa cliente TCP que solicita datos, los envía y recibe el IMC calculado.

## Requisitos
- Python 3.x instalado.
- Estar en la misma red local para que cliente y servidor se conecten.

## Ejecución en Ubuntu
1. Abrir terminal en la carpeta donde estén los archivos.
2. Ejecutar el servidor:
    ```
    python3 servidor.py
    ```
3. En otra terminal o equipo diferente (con la IP del servidor), ejecutar el cliente:
    ```
    python3 cliente.py
    ```
4. Ingresar los datos cuando se soliciten.

## Ejecución en Windows
1. Abrir PowerShell o CMD en la carpeta de los archivos.
2. Ejecutar el servidor:
    ```
    python servidor.py
    ```
3. En otra ventana o equipo diferente, ejecutar el cliente:
    ```
    python cliente.py
    ```
4. Ingresar los datos solicitados.

## Configuración
- Modificar en cliente.py la variable `'IP_DEL_SERVIDOR'` por la IP local del servidor.

## Captura de tráfico con Wireshark
1. Descargar e instalar Wireshark (https://www.wireshark.org/).
2. Abrir Wireshark y seleccionar la interfaz de red correspondiente (p. ej., Wi-Fi o Ethernet).
3. Crear un filtro de captura para tráfico TCP y puerto 5000: tcp.port == 5000
4. Iniciar la captura.
5. Ejecutar cliente y servidor para hacer la comunicación.
6. Detener la captura y guardar el archivo para análisis posterior.

## Referencias
- Protocolo TCP y sockets en Python
- Fórmula IMC: IMC = peso / (altura)^2

