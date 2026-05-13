class SistemaFJException(Exception):
    """Excepción base del sistema Software FJ."""
    pass


class DatoInvalidoException(SistemaFJException):
    """Se lanza cuando un dato ingresado no cumple las validaciones."""
    pass


class ServicioNoDisponibleException(SistemaFJException):
    """Se lanza cuando se intenta usar un servicio no disponible."""
    pass


class ReservaInvalidaException(SistemaFJException):
    """Se lanza cuando una reserva no puede realizarse."""
    pass


class OperacionNoPermitidaException(SistemaFJException):
    """Se lanza cuando una operación no está permitida."""
    pass


class CalculoInvalidoException(SistemaFJException):
    """Se lanza cuando hay errores en cálculos del sistema."""
    pass