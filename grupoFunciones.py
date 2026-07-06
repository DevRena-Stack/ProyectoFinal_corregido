"""
Módulo de funciones y estructuras de datos del sistema.

Contiene los diccionarios principales (clientes y usuarios) y las
funciones para agregar, buscar, modificar y eliminar información,
además de los menús que se muestran en pantalla.
"""

clientes = {}
usuarios = {}


def menuprincipal():
    print("================================")
    print("   M E N Ú  P R I N C I P A L   ")
    print("================================")
    print("       1.- (C) INGRESAR         ")
    print("       2.- (R) MOSTRAR          ")
    print("       3.- (U) MODIFICAR        ")
    print("       4.- (D) ELIMINAR         ")
    print("       5.-     Salir            ")
    print("================================")


def menumostrar():
    print("================================")
    print("     M E N Ú  M O S T R A R     ")
    print("================================")
    print("       1.- MOSTRAR TODO         ")
    print("       2.- MOSTRAR UNO          ")
    print("       3.- MOSTRAR PARCIAL      ")
    print("       4.- VOLVER               ")
    print("================================")


def menuUsuarios():
    print("================================")
    print("   M E N Ú  U S U A R I O S     ")
    print("================================")
    print("       1.-  INICIAR SESIÓN      ")
    print("       2.-  REGISTRAR USUARIO   ")
    print("       3.-  Salir               ")
    print("================================")


def agregarCliente(codigo, run, nombre, apellido, direccion, fono, correo, tipo, monto, deuda):
    """Agrega un nuevo cliente al diccionario 'clientes'.

    La clave del diccionario es el código (ID) del cliente y el valor
    es una lista con todos sus datos, en este orden:
    [codigo, run, nombre, apellido, direccion, fono, correo, tipo, monto, deuda]

    Retorna True si se agregó correctamente, False si ocurrió un error.
    """
    try:
        cliente = [codigo, run, nombre, apellido, direccion, fono, correo, tipo, monto, deuda]
        clientes[codigo] = cliente
        return True
    except Exception:
        return False


def buscarCliente(mod):
    """Busca un cliente por su código (ID).

    Retorna la lista de datos del cliente, o None si el código no
    existe. Quien llame a esta función debe comprobar si el resultado
    es None antes de usarlo, para evitar que el programa se caiga.
    """
    return clientes.get(mod)


def modificarDatos(mod, listanuevos):
    """Reemplaza los datos de un cliente existente.

    Retorna True si el cliente existía y se modificó, False si el
    código no corresponde a ningún cliente registrado.
    """
    if mod in clientes:
        clientes[mod] = listanuevos
        return True
    return False


def eliminarDatos(elim):
    """Elimina un cliente por su código (ID).

    Retorna True si existía y se eliminó, False si no se encontró
    ningún cliente con ese código (evita que 'del' lance un error).
    """
    if elim in clientes:
        del clientes[elim]
        return True
    return False


def ingresoUsuarios(codigo, username, clave, nombre, apellidos, correo):
    """Registra un nuevo usuario en el diccionario 'usuarios'.

    Retorna False si el nombre de usuario ya existe (para no
    sobrescribir una cuenta existente), y True si el registro fue
    exitoso.
    """
    if username in usuarios:
        return False
    usuario = [codigo, username, clave, nombre, apellidos, correo]
    usuarios[username] = usuario
    return True
