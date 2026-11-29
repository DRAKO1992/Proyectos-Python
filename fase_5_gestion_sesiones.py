"""
    Nombre del estudiante: José Uriel Clavijo Ortiz
    Grupo: 213022_273
    Programa: Ingeniería de Sistemas
    Curso: Fundamentos de Programación (213022)
    Código fuente: autoría propia

"""

MIN_SESIONES = 5


def mostrarTitulo():
    print('\n┌──────────────────────────────────────┐')
    print('│          GESTIÓN DE SESIONES         │')
    print('└──────────────────────────────────────┘')


def leerEntero(mensaje):
    # Repite la pregunta hasta recibir un número entero mayor o igual a 0.
    while True:
        valor = input(mensaje).strip()
        if valor.isdigit():
            return int(valor)
        print('Valor inválido. Ingrese un número entero mayor o igual a 0.')


def idRegistrado(idCliente, sesiones):
    # Devuelve True si el ID ya existe en la matriz.
    for sesion in sesiones:
        if sesion[0] == idCliente:
            return True
    return False


def leerIdCliente(sesiones):
    # Pide un ID que no esté vacío ni repetido.
    while True:
        idCliente = input('\nIngrese el ID del cliente: ').strip().upper()
        if idCliente == '':
            print('El ID no puede estar vacío.')
        elif idRegistrado(idCliente, sesiones):
            print(f'El ID {idCliente} ya fue registrado. Ingrese otro.')
        else:
            return idCliente


def deseaContinuar():
    respuesta = input('\n¿Desea registrar otra sesión? (s/n): ').strip().lower()
    while respuesta not in ('s', 'n'):
        respuesta = input('Ingrese "s" para sí o "n" para no: ').strip().lower()
    return respuesta == 's'


def registrarSesiones():
    # Construye la matriz de sesiones: cada fila es [ID, duración, clics].
    sesiones = []
    continuar = True

    while continuar:
        idCliente = leerIdCliente(sesiones)
        duracion = leerEntero('Ingrese la duración de la sesión (en segundos): ')
        numClics = leerEntero('Ingrese el número de clics: ')
        sesiones.append([idCliente, duracion, numClics])

        # Solo se puede terminar cuando hay al menos 5 sesiones.
        if len(sesiones) >= MIN_SESIONES:
            continuar = deseaContinuar()
        else:
            print(f'Sesiones registradas: {len(sesiones)} de {MIN_SESIONES} mínimas.')

    return sesiones


def clasificarCompromiso(duracion, numClics):
    # Alto: duración > 180 segundos y clics > 8.
    if duracion > 180 and numClics > 8:
        return 'Alto'

    # Bajo: duración < 60 segundos o clics < 3.
    if duracion < 60 or numClics < 3:
        return 'Bajo'

    # Medio: cualquier otro caso.
    return 'Medio'


def mostrarSesiones(sesiones):
    print('\n┌──────────────────────────────────────────────────┐')
    print('│              SESIONES REGISTRADAS                │')
    print('├────────────────┬────────────────────┬────────────┤')
    print('│ ID del cliente │ Duración (segundos)│   Clics    │')
    print('├────────────────┼────────────────────┼────────────┤')
    for sesion in sesiones:
        print(f'│ {sesion[0][:14]:<14} │ {sesion[1]:^18} │ {sesion[2]:^10} │')
    print('└────────────────┴────────────────────┴────────────┘')


def mostrarInforme(sesiones):
    print('\n┌─────────────────────────────────┐')
    print('│      INFORME DE COMPROMISO      │')
    print('├────────────────┬────────────────┤')
    print('│ ID del cliente │ Clasificación  │')
    print('├────────────────┼────────────────┤')
    for sesion in sesiones:
        compromiso = clasificarCompromiso(sesion[1], sesion[2])
        print(f'│ {sesion[0][:14]:<14} │ {compromiso:^14} │')
    print('└────────────────┴────────────────┘')


# Programa principal
mostrarTitulo()
sesiones = registrarSesiones()
mostrarSesiones(sesiones)
mostrarInforme(sesiones)
