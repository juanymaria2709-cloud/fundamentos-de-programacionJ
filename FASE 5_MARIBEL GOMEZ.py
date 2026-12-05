
# VERIFICACION DE LA FASE 5
# Evaluacion del compromiso de cada sesion

def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Datos de prueba:
# (duracion, clics, resultado esperado)

pruebas = [
    (220, 12, "Alto"),
    (45, 5, "Bajo"),
    (120, 6, "Medio"),
    (200, 4, "Medio"),
    (50, 2, "Bajo"),
    (180, 9, "Medio"),
    (181, 8, "Medio"),
    (60, 3, "Medio"),
    (59, 8, "Bajo"),
    (100, 2, "Bajo")
]

print("VERIFICACION DEL PROGRAMA")
print("-------------------------")

for numero, prueba in enumerate(pruebas, start=1):

    duracion, clics, esperado = prueba

    obtenido = clasificar_compromiso(duracion, clics)

    print("Prueba:", numero)
    print("Resultado esperado:", esperado)
    print("Resultado obtenido:", obtenido)

    assert obtenido == esperado, "Error en la prueba"

    print("Estado: CORRECTO")
    print("-------------------------")

print("TODAS LAS PRUEBAS FUERON APROBADAS")