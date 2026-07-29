# Programa para calcular el salario neto

salario = float(input("Ingrese el salario bruto: "))
impuestos = float(input("Ingrese el porcentaje de impuestos: "))
deducciones = float(input("Ingrese el porcentaje de deducciones: "))

total_descuento = (impuestos + deducciones) / 100

salario_neto = salario - (salario * total_descuento)

print("El salario neto es:", salario_neto)