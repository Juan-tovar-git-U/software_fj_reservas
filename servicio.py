from abc import ABC, abstractmethod
from excepciones import (
    DatoInvalidoException,
    ServicioNoDisponibleException,
    CalculoInvalidoException
)


class Servicio(ABC):
    """
    Clase abstracta Servicio.
    """

    def __init__(self, codigo, nombre, costo_base, disponible=True):
        if not codigo:
            raise DatoInvalidoException("El código del servicio es obligatorio.")

        if not nombre or len(nombre.strip()) < 3:
            raise DatoInvalidoException("El nombre del servicio debe tener al menos 3 caracteres.")

        if costo_base <= 0:
            raise DatoInvalidoException("El costo base debe ser mayor que cero.")

        self._codigo = codigo
        self._nombre = nombre
        self._costo_base = costo_base
        self._disponible = disponible

    @property
    def codigo(self):
        return self._codigo

    @property
    def nombre(self):
        return self._nombre

    @property
    def disponible(self):
        return self._disponible

    def validar_disponibilidad(self):
        if not self._disponible:
            raise ServicioNoDisponibleException(
                f"El servicio {self._nombre} no está disponible."
            )

    @abstractmethod
    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def describir_servicio(self):
        pass


class ReservaSala(Servicio):
    """
    Servicio especializado para reserva de salas.
    """

    def __init__(self, codigo, nombre, costo_base, capacidad, disponible=True):
        super().__init__(codigo, nombre, costo_base, disponible)

        if capacidad <= 0:
            raise DatoInvalidoException("La capacidad de la sala debe ser mayor que cero.")

        self.__capacidad = capacidad

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoInvalidoException("La duración debe ser mayor que cero.")

            subtotal = self._costo_base * duracion
            total = subtotal + (subtotal * impuesto) - descuento

            if total < 0:
                raise CalculoInvalidoException("El costo total no puede ser negativo.")

            return total

        except TypeError as error:
            raise CalculoInvalidoException("Error en los tipos de datos del cálculo.") from error

    def describir_servicio(self):
        return f"Reserva de sala: {self._nombre}, capacidad: {self.__capacidad} personas."


class AlquilerEquipo(Servicio):
    """
    Servicio especializado para alquiler de equipos.
    """

    def __init__(self, codigo, nombre, costo_base, tipo_equipo, disponible=True):
        super().__init__(codigo, nombre, costo_base, disponible)

        if not tipo_equipo:
            raise DatoInvalidoException("El tipo de equipo es obligatorio.")

        self.__tipo_equipo = tipo_equipo

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoInvalidoException("La duración del alquiler debe ser mayor que cero.")

            recargo_mantenimiento = 15000
            subtotal = (self._costo_base * duracion) + recargo_mantenimiento
            total = subtotal + (subtotal * impuesto) - descuento

            if total < 0:
                raise CalculoInvalidoException("El costo total del alquiler no puede ser negativo.")

            return total

        except TypeError as error:
            raise CalculoInvalidoException("Error calculando el alquiler del equipo.") from error

    def describir_servicio(self):
        return f"Alquiler de equipo: {self._nombre}, tipo: {self.__tipo_equipo}."


class AsesoriaEspecializada(Servicio):
    """
    Servicio especializado para asesorías.
    """

    def __init__(self, codigo, nombre, costo_base, area, disponible=True):
        super().__init__(codigo, nombre, costo_base, disponible)

        if not area:
            raise DatoInvalidoException("El área de asesoría es obligatoria.")

        self.__area = area

    def calcular_costo(self, duracion, impuesto=0, descuento=0):
        try:
            if duracion <= 0:
                raise CalculoInvalidoException("La duración de la asesoría debe ser mayor que cero.")

            tarifa_profesional = 50000
            subtotal = (self._costo_base * duracion) + tarifa_profesional
            total = subtotal + (subtotal * impuesto) - descuento

            if total < 0:
                raise CalculoInvalidoException("El costo total de la asesoría no puede ser negativo.")

            return total

        except TypeError as error:
            raise CalculoInvalidoException("Error calculando el costo de asesoría.") from error

    def describir_servicio(self):
        return f"Asesoría especializada: {self._nombre}, área: {self.__area}."