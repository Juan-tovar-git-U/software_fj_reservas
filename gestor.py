from logger_config import configurar_logger
from excepciones import SistemaFJException


class GestorSistema:
    """
    Clase gestora que maneja listas internas de clientes, servicios y reservas.
    """

    def __init__(self):
        self.clientes = []
        self.servicios = []
        self.reservas = []
        self.logger = configurar_logger()

    def registrar_cliente(self, cliente):
        try:
            self.clientes.append(cliente)

        except Exception as error:
            self.logger.error(f"Error inesperado registrando cliente: {error}")

        else:
            self.logger.info(f"Cliente registrado correctamente: {cliente.nombre}")
            print(f"Cliente registrado: {cliente.nombre}")

        finally:
            print("Operación de registro de cliente terminada.")

    def registrar_servicio(self, servicio):
        try:
            self.servicios.append(servicio)

        except Exception as error:
            self.logger.error(f"Error inesperado registrando servicio: {error}")

        else:
            self.logger.info(f"Servicio registrado correctamente: {servicio.nombre}")
            print(f"Servicio registrado: {servicio.nombre}")

        finally:
            print("Operación de registro de servicio terminada.")

    def registrar_reserva(self, reserva):
        try:
            self.reservas.append(reserva)

        except Exception as error:
            self.logger.error(f"Error inesperado registrando reserva: {error}")

        else:
            self.logger.info("Reserva registrada correctamente.")
            print("Reserva registrada correctamente.")

        finally:
            print("Operación de registro de reserva terminada.")

    def manejar_error(self, error):
        if isinstance(error, SistemaFJException):
            self.logger.error(f"Error controlado: {error}")
            print(f"Error controlado: {error}")
        else:
            self.logger.critical(f"Error grave no controlado: {error}")
            print(f"Error grave no controlado: {error}")

    def mostrar_resumen(self):
        print("\n========== RESUMEN DEL SISTEMA ==========")
        print(f"Clientes registrados: {len(self.clientes)}")
        print(f"Servicios registrados: {len(self.servicios)}")
        print(f"Reservas registradas: {len(self.reservas)}")

        print("\n--- Clientes ---")
        for cliente in self.clientes:
            print(cliente.mostrar_informacion())

        print("\n--- Servicios ---")
        for servicio in self.servicios:
            print(servicio.describir_servicio())

        print("\n--- Reservas ---")
        for reserva in self.reservas:
            print(reserva.mostrar_reserva())