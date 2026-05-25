# MATRIZ CON NOMBRE Y HORAS TRABAJADAS DE LUNES A VIERNES 
recursos = [
    ["Jose", 8, 9, 8, 10, 9],
    ["Miguel", 7, 8, 8, 7, 8],
    ["Paula", 8, 9, 9, 9, 10],
    ["claudia", 6, 10, 8, 7, 6]
]

# FUNCION CALCULAR HORAS Y CLASIFICACION
def calcular_horas(horas):
    total = sum(horas)

    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"

    return total, clasificacion


# RESULTADOS
print("REPORTE DE HORAS SEMANALES\n")

for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]

    total, clasificacion = calcular_horas(horas)

    print("Nombre:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)
    print("---------------------------")