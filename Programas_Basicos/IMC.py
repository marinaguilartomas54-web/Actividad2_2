# Programa para calcular el IMC

peso = float(input("Ingrese su peso en kg: "))
altura = float(input("Ingrese su altura en metros: "))

imc = peso / (altura * altura)

print("Su IMC es:", imc)