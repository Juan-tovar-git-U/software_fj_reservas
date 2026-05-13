from excepciones import ReservaInvalidaException, OperacionNoPermitidaException


class Reserva:
    """
    Clase Reserva que integra cliente, servicio, duración y estado.
    """

    ESTADO_PENDIENTE = "Pendiente"
    ESTADO_CONFIRMADA = "Confirmada"
    ESTADO_CANCELADA = "Cancelada"
    ESTADO_PROCESADA = "Procesada"

    def __init__(self, cliente, servicio, duracion):
        if cliente is None:
            raise ReservaInvalidaException("La reserva debe tener un cliente.")

        if servicio is None:
            raise ReservaInvalidaException("La reserva debe tener un servicio.")

        if duracion <= 0:
            raise ReservaInvalidaException("La duración de la reserva debe ser mayor que cero.")

        self.__cliente = cliente
        self.__servicio = servicio
        self.__duracion = duracion
        self.__estado = self.ESTADO_PENDIENTE
        self.__costo_total = 0

    @property
    def estado(self):
        return self.__estado

    @property
    def costo_total(self):
        return self.__costo_total

    def confirmar(self):
        if self.__estado == self.ESTADO_CANCELADA:
            raise OperacionNoPermitidaException("No se puede confirmar una reserva cancelada.")

        self.__servicio.validar_disponibilidad()
        self.__estado = self.ESTADO_CONFIRMADA

    def cancelar(self):
        if self.__estado == self.ESTADO_PROCESADA:
            raise OperacionNoPermitidaException("No se puede cancelar una reserva procesada.")

        self.__estado = self.ESTADO_CANCELADA

    def procesar(self, impuesto=0.19, descuento=0):
        try:
            if self.__estado != self.ESTADO_CONFIRMADA:
                raise OperacionNoPermitidaException(
                    "Solo se pueden procesar reservas confirmadas."
                )

            self.__costo_total = self.__servicio.calcular_costo(
                self.__duracion,
                impuesto,
                descuento
            )

        except Exception as error:
            raise ReservaInvalidaException("Error al procesar la reserva.") from error

        else:
            self.__estado = self.ESTADO_PROCESADA
            return self.__costo_total

        finally:
            print("Proceso de reserva finalizado.")

    def mostrar_reserva(self):
        return (
            f"Cliente: {self.__cliente.nombre} | "
            f"Servicio: {self.__servicio.nombre} | "
            f"Duración: {self.__duracion} horas | "
            f"Estado: {self.__estado} | "
            f"Costo total: ${self.__costo_total:,.0f}"
        )