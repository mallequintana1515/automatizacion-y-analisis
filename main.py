print("=== Automatizador de Producción Ganadera ===")

animal = input("Ingresa el nombre del animal: ")

dia1 = float(input("Ingresa los litros del día 1: "))
dia2 = float(input("Ingresa los litros del día 2: "))
dia3 = float(input("Ingresa los litros del día 3: "))

total = dia1 + dia2 + dia3
promedio = total / 3

if promedio < 8:
    estado = "Producción baja"
else:
    estado = "Producción adecuada"

print("----- REPORTE FINAL -----")
print("Animal:", animal)
print("Total producido:", total, "litros")
print("Promedio diario:", promedio, "litros")
print("Estado:", estado)

archivo = open("reporte_produccion.txt", "w", encoding="utf-8")
archivo.write("REPORTE DE PRODUCCIÓN GANADERA\n")
archivo.write("Animal: " + animal + "\n")
archivo.write("Total producido: " + str(total) + " litros\n")
archivo.write("Promedio diario: " + str(promedio) + " litros\n")
archivo.write("Estado: " + estado + "\n")
archivo.close()

print("El archivo reporte_produccion.txt fue creado correctamente.")
