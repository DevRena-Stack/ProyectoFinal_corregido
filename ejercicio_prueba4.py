import grupoFunciones as g
import getpass

idcliente = 0
idusuario = 0

TIPOS_CLIENTE = [
    [101, "Plata"],
    [102, "Oro"],
    [103, "Platino"],
]


def ingresardatos():
    print("=================================")
    print("     INGRESAR DATOS CLIENTE      ")
    print("=================================")
    run = input("INGRESE RUN : ")
    nombre = input("INGRESE NOMBRE : ")
    apellido = input("INGRESE APELLIDO : ")
    direccion = input("INGRESE DIRECCION : ")
    fono = input("INGRESE TELEFONO : ")
    correo = input("INGRESE CORREO : ")

    print("--------------------------------------------")
    for tipo in TIPOS_CLIENTE:
        print(" CODIGO : {} - {}.".format(tipo[0], tipo[1]))
    print("--------------------------------------------")

    codigos_validos = [t[0] for t in TIPOS_CLIENTE]
    tipo = None
    while tipo is None:
        try:
            valor = int(input("Ingrese el codigo del Tipo de Cliente: "))
            if valor in codigos_validos:
                tipo = valor
            else:
                print("Código de tipo inválido, intente nuevamente.")
        except ValueError:
            print("Debe ingresar un número válido.")

    monto = None
    while monto is None:
        try:
            monto = float(input("INGRESE MONTO CREDITO : "))
        except ValueError:
            print("Debe ingresar un monto numérico válido.")

    global idcliente
    idcliente += 1
    codigo = idcliente
    deuda = 0
    if g.agregarCliente(codigo, run, nombre, apellido, direccion, fono, correo, tipo, monto, deuda):
        print("INCORPORACIÓN EXITOSA")
    else:
        print("INCORPORACIÓN FALLIDA")


def mostrar():
    while True:
        g.menumostrar()
        try:
            op2 = int(input("  INGRESE OPCIÓN : "))
        except ValueError:
            print("Opción inválida, debe ingresar un número.")
            continue

        if op2 == 1:
            mostrartodo()
            input("\n\n PRESIONE ENTER PARA CONTINUAR")
        elif op2 == 2:
            mostraruno()
        elif op2 == 3:
            mostrarparcial()
        elif op2 == 4:
            break
        else:
            print("Opción Fuera de Rango")


def mostrartodo():
    print("=================================")
    print("  MUESTRA DE TODOS LOS CLIENTES  ")
    print("=================================")
    if not g.clientes:
        print("No hay clientes registrados.")
        return
    for cliente, dato in g.clientes.items():
        print(
            " ID : {} - RUN : {} - NOMBRE : {} - APELLIDO : {} - DIRECCION : {} - FONO : {} - CORREO : {} - MONTO CRÉDITO : {} - DEUDA : {} - TIPO : {} ".format(
                cliente, dato[1], dato[2], dato[3], dato[4], dato[5], dato[6], dato[8], dato[9], dato[7]))
        print("-------------------------------------------------------------------------------------------------------------------------------------------------")


def mostraruno():
    print("=================================")
    print("   MUESTRA DE DATOS PARTICULAR   ")
    print("=================================")
    try:
        op = int(input("\n Ingrese valor del ID del Cliente que desea Mostrar los Datos : "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    datos = g.buscarCliente(op)
    if datos is None:
        print(f"No existe ningún cliente con el ID {op}.")
        return

    print("\n=======================================")
    print("    MUESTRA  DE  DATOS  DEL   CLIENTE   ")
    print("=======================================")
    print(" ID            : {} ".format(datos[0]))
    print(" RUN           : {} ".format(datos[1]))
    print(" NOMBRE        : {} ".format(datos[2]))
    print(" APELLIDO      : {} ".format(datos[3]))
    print(" DIRECCION     : {} ".format(datos[4]))
    print(" FONO          : {} ".format(datos[5]))
    print(" CORREO        : {} ".format(datos[6]))
    print(" TIPO          : {} ".format(datos[7]))
    print(" MONTO CREDITO : {} ".format(datos[8]))
    print(" DEUDA         : {} ".format(datos[9]))
    print("-----------------------------------------")
    input("\n\n PRESIONE ENTER PARA CONTINUAR")


def mostrarparcial():
    print("=======================================")
    print("   MUESTRA PARCIALMENTE LOS CLIENTES   ")
    print("=======================================")
    try:
        cant = int(input("\nIngrese la Cantidad de Clientes a Mostrar : "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return
    if cant < 0:
        print("La cantidad no puede ser negativa.")
        return

    datos = list(g.clientes.items())[:cant]
    if not datos:
        print("No hay clientes para mostrar.")
        return

    for cliente, dato in datos:
        print(
            " ID : {} - RUN : {} - NOMBRE : {} - APELLIDO : {} - DIRECCION : {} - FONO : {} - CORREO : {} - MONTO CRÉDITO : {} - DEUDA : {} - TIPO : {} ".format(
                cliente, dato[1], dato[2], dato[3], dato[4], dato[5], dato[6], dato[8], dato[9], dato[7]))
        print("-------------------------------------------------------------------------------------------------------------------------------------------------")
    input("\n\n PRESIONE ENTER PARA CONTINUAR")


def modifica(cadena, actual):
    """Pregunta si se desea modificar un campo y retorna el valor final
    (el nuevo, si el usuario acepta, o el actual si no)."""
    opm = input(f"DESEA MODIFICAR EL {cadena} : {actual} - [SI/NO] ")
    if opm.strip().lower() == "si":
        return input(f"INGRESE {cadena} : ")
    return actual


def modificardatos():
    print("===================================")
    print("      MODULO MODIFICAR CLIENTE     ")
    print("===================================")
    mostrartodo()
    try:
        mod = int(input("\n Ingrese valor de ID del Cliente que desea Modificar : "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    datos = g.buscarCliente(mod)
    if datos is None:
        print(f"No existe ningún cliente con el ID {mod}.")
        return

    print(" ID         : {} ".format(datos[0]))
    print(" RUN        : {} ".format(datos[1]))

    nombre = modifica("NOMBRE", datos[2])
    apellido = modifica("APELLIDO", datos[3])
    direccion = modifica("DIRECCIÓN", datos[4])
    telefono = modifica("TELÉFONO", datos[5])
    correo = modifica("CORREO", datos[6])

    print("--------------------------------------------")
    for tipo_cli in TIPOS_CLIENTE:
        print(" CODIGO : {} - {}.".format(tipo_cli[0], tipo_cli[1]))
    print("--------------------------------------------")
    opm = input("DESEA MODIFICAR EL TIPO : {} - [SI/NO] ".format(datos[7]))
    if opm.strip().lower() == "si":
        tipo = input("INGRESE EL TIPO : ")
    else:
        tipo = datos[7]

    monto = modifica("MONTO DE CREDITO", datos[8])
    deuda = modifica("DEUDA", datos[9])

    nuevalista = [datos[0], datos[1], nombre, apellido, direccion, telefono, correo, tipo, monto, deuda]
    if g.modificarDatos(mod, nuevalista):
        print("MODIFICACIÓN EXITOSA")
    else:
        print("MODIFICACIÓN FALLIDA")


def eliminardatos():
    print("===================================")
    print("      MODULO ELIMINAR CLIENTE      ")
    print("===================================")
    mostrartodo()
    try:
        elim = int(input("Ingrese valor de ID del Cliente que desea Eliminar : "))
    except ValueError:
        print("Debe ingresar un número válido.")
        return

    if g.eliminarDatos(elim):
        print("CLIENTE ELIMINADO CORRECTAMENTE")
    else:
        print(f"No existe ningún cliente con el ID {elim}.")


def ingresoUsuarios():
    print("=======================================")
    print("        INGRESO DE USUARIO             ")
    print("=======================================")
    username = input("INGRESE NOMBRE DE USUARIO: ")
    clave = getpass.getpass("INGRESE PASSWORD: ")
    nombre = input("INGRESE NOMBRE: ")
    apellidos = input("INGRESE APELLIDOS: ")
    correo = input("INGRESE CORREO: ")
    print("=======================================")

    global idusuario
    idusuario += 1
    codigo = idusuario
    if g.ingresoUsuarios(codigo, username, clave, nombre, apellidos, correo):
        print("USUARIO REGISTRADO EXITOSAMENTE")
    else:
        idusuario -= 1  # el registro falló, no se debe consumir el ID
        print("El nombre de usuario ya existe. Intente con otro.")


def main():
    while True:
        g.menuUsuarios()
        try:
            opUsu = int(input("INGRESE OPCIÓN: "))
        except:
            print("Opción inválida, debe ingresar un número.")
            continue

        if opUsu == 1:
            user = input("Ingrese nombre de usuario: ")
            clave = getpass.getpass('Ingrese su password:')
            usuario = g.usuarios.get(user)
            if usuario:
                if usuario[2] == clave:
                    # No se imprime la contraseña (usuario[2]) en pantalla.
                    print(f"Bienvenido {usuario[3]} {usuario[4]} - id: {usuario[0]}.")
                    input("Presiona ENTRAR para ingresar al Menú Principal.")
                    while True:  # Bucle para el Menú Principal
                        g.menuprincipal()
                        try:
                            op = int(input("INGRESE OPCIÓN: "))
                        except ValueError:
                            print("Opción inválida, debe ingresar un número.")
                            continue

                        if op == 1:
                            ingresardatos()
                        elif op == 2:
                            mostrar()
                        elif op == 3:
                            modificardatos()
                        elif op == 4:
                            eliminardatos()
                        elif op == 5:
                            opSalir = input("¿DESEA SALIR [SI/NO]: ")
                            if opSalir.strip().lower() == "si":
                                break  # Salir del bucle del Menú Principal
                        else:
                            print("Opción Fuera de Rango")
                    break  # Salir del bucle del Menú de Usuarios
                else:
                    input("Contraseña incorrecta. Presiona ENTER para volver al Menú de Usuarios.")
            else:
                input("Usuario no registrado. Presiona ENTER para volver al Menú de Usuarios.")
        elif opUsu == 2:
            ingresoUsuarios()
        elif opUsu == 3:
            opSalir = input("¿DESEA SALIR [SI/NO]: ")
            if opSalir.strip().lower() == "si":
                break
        else:
            print("Opción Fuera de Rango")


if __name__ == "__main__":
    main()
