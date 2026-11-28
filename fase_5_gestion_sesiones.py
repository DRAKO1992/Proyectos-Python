"""
    Nombre del estudiante: José Uriel Clavijo Ortiz
    Grupo: 213022_273
    Programa: Ingeniería de Sistemas
    Curso: Fundamentos de Programación (213022)
    Código fuente: autoría propia

"""

print('\n┌──────────────────────────────────────┐')
print('│          GESTIÓN DE SESIONES         │')
print('└──────────────────────────────────────┘')

sesiones = []
terminoDeRegistrar = False

while not terminoDeRegistrar:
    idCliente = input('\nIngrese el ID del cliente: ')
    duracion = int(input('\nIngrese la duración de la sesión (en segundos): '))
    numClics = int(input('\nIngrese el número de clics: '))
    
    # Guardar la sesión en la matriz.
    sesiones.append([idCliente, duracion, numClics])

# Permitir finalizar después de registrar al menos 5 sesiones.
    if len(sesiones) >= 5:
        respuesta = input(
    '\n¿Desea registrar otra sesión?\n'
    '0: Sí\n'
    '1: No\n'
    'Seleccione una opción: '
)
        
        while respuesta not in ('0', '1'):
            respuesta = input(
                '\nIngrese una opción válida: 0: Sí, 1: No: '
                )
        
        if (respuesta == 1 or respuesta == '1'):
            terminoDeRegistrar = True
    
def compromisoSesiones(duracion, numClics):
    #  Clasificar como “Alto” si:
    # ▪ Duración > 180 segundos y Clics > 8
    if (duracion > 180 and numClics > 8):
        return 'Alto'

    #  Clasificar como “Bajo” si:
    # ▪ Duración < 60 segundos o Clics < 3
    if (duracion < 60 or numClics < 3):
        return 'Bajo'

    # Clasificar como “Medio” en cualquier otro caso.
    return 'Medio'

print('\n┌──────────────────────────────────────────────────┐')
print('│              SESIONES REGISTRADAS                │')
print('├────────────────┬────────────────────┬────────────┤')
print('│ ID del cliente │ Duración (segundos)│   Clics    │')
print('├────────────────┼────────────────────┼────────────┤')

for sesion in sesiones:
    print(f'│ {sesion[0]:<14} │ {sesion[1]:^18} │ {sesion[2]:^10} │')

print('└────────────────┴────────────────────┴────────────┘')


print('\n┌─────────────────────────────────┐')
print('│      INFORME DE COMPROMISO      │')
print('├────────────────┬────────────────┤')
print('│ ID del cliente │ Clasificación  │')
print('├────────────────┼────────────────┤')

for sesion in sesiones:
    compromiso = compromisoSesiones(sesion[1], sesion[2])
    print(f'│ {sesion[0]:<14} │ {compromiso:^14} │')

print('└────────────────┴────────────────┘')
