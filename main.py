from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva
from gestor import GestorSistema


def ejecutar_operacion(numero, descripcion, funcion, gestor):
    print(f"\nOperación {numero}: {descripcion}")

    try:
        funcion()

    except Exception as error:
        gestor.manejar_error(error)

    else:
        print("Operación ejecutada correctamente.")

    finally:
        print(f"Fin de la operación {numero}.")


def main():
    gestor = GestorSistema()

    clientes_creados = {}
    servicios_creados = {}
    reservas_creadas = {}

    # 1. Registro válido de cliente
    def operacion_1():
        cliente = Cliente("C001", "Juan Pérez", "juan.perez@email.com", "3001234567")
        clientes_creados["juan"] = cliente
        gestor.registrar_cliente(cliente)

    # 2. Registro inválido de cliente
    def operacion_2():
        cliente = Cliente("C002", "Ana", "correo-invalido", "123")
        clientes_creados["ana"] = cliente
        gestor.registrar_cliente(cliente)

    # 3. Registro válido de servicio: sala
    def operacion_3():
        servicio = ReservaSala("S001", "Sala Ejecutiva", 40000, 12)
        servicios_creados["sala"] = servicio
        gestor.registrar_servicio(servicio)

    # 4. Registro válido de servicio: equipo
    def operacion_4():
        servicio = AlquilerEquipo("S002", "Video Beam", 30000, "Proyector")
        servicios_creados["equipo"] = servicio
        gestor.registrar_servicio(servicio)

    # 5. Registro válido de servicio: asesoría
    def operacion_5():
        servicio = AsesoriaEspecializada("S003", "Asesoría en Python", 60000, "Programación")
        servicios_creados["asesoria"] = servicio
        gestor.registrar_servicio(servicio)

    # 6. Registro incorrecto de servicio
    def operacion_6():
        servicio = ReservaSala("S004", "SA", -10000, 0)
        servicios_creados["servicio_malo"] = servicio
        gestor.registrar_servicio(servicio)

    # 7. Reserva exitosa
    def operacion_7():
        reserva = Reserva(clientes_creados["juan"], servicios_creados["sala"], 3)
        reserva.confirmar()
        reserva.procesar(impuesto=0.19, descuento=5000)
        reservas_creadas["reserva_1"] = reserva
        gestor.registrar_reserva(reserva)

    # 8. Reserva fallida por duración inválida
    def operacion_8():
        reserva = Reserva(clientes_creados["juan"], servicios_creados["equipo"], -2)
        reservas_creadas["reserva_2"] = reserva
        gestor.registrar_reserva(reserva)

    # 9. Reserva cancelada y luego intento de confirmación
    def operacion_9():
        reserva = Reserva(clientes_creados["juan"], servicios_creados["asesoria"], 2)
        reserva.cancelar()
        reserva.confirmar()
        reservas_creadas["reserva_3"] = reserva
        gestor.registrar_reserva(reserva)

    # 10. Intento de procesar reserva sin confirmar
    def operacion_10():
        reserva = Reserva(clientes_creados["juan"], servicios_creados["equipo"], 4)
        reserva.procesar()
        reservas_creadas["reserva_4"] = reserva
        gestor.registrar_reserva(reserva)

    operaciones = [
        ("Registrar cliente válido", operacion_1),
        ("Registrar cliente inválido", operacion_2),
        ("Crear servicio de reserva de sala", operacion_3),
        ("Crear servicio de alquiler de equipo", operacion_4),
        ("Crear servicio de asesoría especializada", operacion_5),
        ("Crear servicio inválido", operacion_6),
        ("Crear y procesar reserva exitosa", operacion_7),
        ("Crear reserva con duración inválida", operacion_8),
        ("Cancelar reserva e intentar confirmarla", operacion_9),
        ("Procesar reserva sin confirmar", operacion_10),
    ]

    for indice, datos in enumerate(operaciones, start=1):
        descripcion, funcion = datos
        ejecutar_operacion(indice, descripcion, funcion, gestor)

    gestor.mostrar_resumen()

    print("\nRevise el archivo logs/sistema_fj.log para ver eventos y errores registrados.")


if __name__ == "__main__":
    main()