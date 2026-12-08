# ==========================================
# INTERCAMBIO NAVIDEÑO 2026
# MÓDULO DE PARTICIPANTES
# ==========================================


# ==========================================
# PARTICIPANTES REGISTRADOS
# ==========================================

# Usuario Bosch : Nombre completo

PARTICIPANTES = {

    "fle1tl": "Flores Garcia Erika",

    "chr4tl": "Chavez Gonzalez Roberto",

    "ajv3tl": "Alvarez Morales Jose Bryant",

    "gah4tl": "Garcia Tellez Hector Omar",

    "fsj6tl": "Flores Arizmendi Laura Janeth",

    "vsk4tl": "Vilchis Kuri Karina",

    "gua6tl": "Guzman Martinez Arturo",

    "can2tl": "Canas Reynoso Nancy",

    "opl1tl": "Ortiz Pacheco Luis Manuel",

    "cac3tl": "Carmona Espinosa Maria Del Rocio",

    "rs79tl": "Reyes Valenzuela Norma Beatriz"

}


# ==========================================
# NUEVO SORTEO ALEATORIO
# ==========================================

# Distribución generada aleatoriamente.
#
# Nadie se asigna a sí mismo.
# Todos reciben un regalo.
# Ningún destinatario se repite.
#
# Las asignaciones permanecen fijas.


# ==========================================
# NUEVO SORTEO ALEATORIO
# INTERCAMBIO NAVIDEÑO 2026
# ==========================================

ASIGNACIONES = {
    "fle1tl": "gah4tl",
    "chr4tl": "rs79tl",
    "ajv3tl": "fle1tl",
    "gah4tl": "can2tl",
    "fsj6tl": "gua6tl",
    "vsk4tl": "opl1tl",
    "gua6tl": "ajv3tl",
    "can2tl": "cac3tl",
    "opl1tl": "fsj6tl",
    "cac3tl": "chr4tl",
    "rs79tl": "vsk4tl",
}



# ==========================================
# VALIDAR ASIGNACIONES
# ==========================================

def validar_asignaciones():

    usuarios = set(PARTICIPANTES.keys())

    origenes = set(ASIGNACIONES.keys())

    destinos = list(ASIGNACIONES.values())

    # Verificar que todos tengan asignación

    if usuarios != origenes:

        raise ValueError(
            "No todos los participantes tienen asignación."
        )

    # Verificar que todos reciban un regalo

    if set(destinos) != usuarios:

        raise ValueError(
            "Las asignaciones no cubren a todos los participantes."
        )

    # Verificar que no existan destinatarios repetidos

    if len(destinos) != len(set(destinos)):

        raise ValueError(
            "Existen destinatarios repetidos."
        )

    # Verificar que nadie se asigne a sí mismo

    for usuario, destinatario in ASIGNACIONES.items():

        if usuario == destinatario:

            raise ValueError(
                f"El usuario {usuario} se asignó a sí mismo."
            )

    return True


# ==========================================
# OBTENER ASIGNACIÓN
# ==========================================

def obtener_asignacion(usuario):

    # Normalizar usuario

    usuario = usuario.strip().lower()

    # Permitir introducir el correo completo

    if usuario.endswith("@bosch.com"):

        usuario = usuario.replace(
            "@bosch.com",
            ""
        )

    # Verificar que exista

    if usuario not in PARTICIPANTES:

        return None

    # Obtener destinatario

    usuario_asignado = ASIGNACIONES.get(usuario)

    if usuario_asignado is None:

        return None

    # Devolver nombre completo

    return PARTICIPANTES.get(usuario_asignado)


# ==========================================
# CONTAR PARTICIPANTES
# ==========================================

def contar_participantes():

    return len(PARTICIPANTES)


# ==========================================
# EJECUTAR VALIDACIÓN
# ==========================================

validar_asignaciones()