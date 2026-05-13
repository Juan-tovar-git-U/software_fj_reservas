from entidad import EntidadSistema
from excepciones import DatoInvalidoException


class Cliente(EntidadSistema):
    """
    Clase Cliente con encapsulación y validaciones robustas.
    """

    def __init__(self, identificador, nombre, correo, telefono):
        super().__init__(identificador)
        self.__nombre = None
        self.__correo = None
        self.__telefono = None

        self.nombre = nombre
        self.correo = correo
        self.telefono = telefono

    @property
    def nombre(self):
        return self.__nombre

    @nombre.setter
    def nombre(self, valor):
        if not valor or len(valor.strip()) < 3:
            raise DatoInvalidoException("El nombre debe tener al menos 3 caracteres.")
        self.__nombre = valor.strip()

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        if not valor or "@" not in valor or "." not in valor:
            raise DatoInvalidoException("El correo electrónico no es válido.")
        self.__correo = valor.strip()

    @property
    def telefono(self):
        return self.__telefono

    @telefono.setter
    def telefono(self, valor):
        if not str(valor).isdigit() or len(str(valor)) < 7:
            raise DatoInvalidoException("El teléfono debe ser numérico y tener mínimo 7 dígitos.")
        self.__telefono = str(valor)

    def mostrar_informacion(self):
        return f"Cliente: {self.__nombre} | Correo: {self.__correo} | Teléfono: {self.__telefono}"

    def __str__(self):
        return self.mostrar_informacion()