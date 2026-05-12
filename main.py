# Clase Cliente
class Cliente:

    def __init__(self, nombre, cedula):
        try:
            if not nombre:
                raise ValueError("El nombre no puede estar vacío")

            if not cedula:
                raise ValueError("La cédula no puede estar vacía")

            self.nombre = nombre
            self.cedula = cedula

            print("Cliente registrado correctamente")

        except ValueError as error:
            print("Error:", error)


# Prueba del programa
cliente1 = Cliente("Juan", "12345")
cliente2 = Cliente("", "67890")  # Esto generará error
# Clase Servicio
class Servicio:

    def __init__(self, nombre_servicio, precio):
        try:
            if precio <= 0:
                raise ValueError("El precio debe ser mayor a cero")

            self.nombre_servicio = nombre_servicio
            self.precio = precio

            print("Servicio creado correctamente")

        except ValueError as error:
            print("Error:", error)


# Pruebas
servicio1 = Servicio("Reserva de Sala", 100)
servicio2 = Servicio("Alquiler de Equipos", -50)  # Genera error
# Clase Reserva
class Reserva:

    def __init__(self, cliente, servicio):
        try:
            if cliente.nombre == "":
                raise ValueError("Cliente inválido")

            self.cliente = cliente
            self.servicio = servicio

            print("Reserva creada exitosamente")
            print("Cliente:", self.cliente.nombre)
            print("Servicio:", self.servicio.nombre_servicio)

        except ValueError as error:
            print("Error en la reserva:", error)


# Prueba
reserva1 = Reserva(cliente1, servicio1)
# Guardar errores en archivo
try:
    numero = int(input("Ingrese un número: "))
except ValueError:

    archivo = open("errores.txt", "a")
    archivo.write("Error: se ingresó un dato inválido\n")
    archivo.close()

    print("Error guardado en el archivo")