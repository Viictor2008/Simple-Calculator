primer_numero = int(input("Introduce el primer número\n"))
segundo_numero = int(input("Introduce el segundo número\n"))
operacion = input("Introduce la ecuación a resolver entre +, -, *, y /\n")

if operacion == "+":
   resultado = primer_numero + segundo_numero
elif operacion == "-":
   resultado = primer_numero - segundo_numero
elif operacion == "*":
   resultado = primer_numero * segundo_numero
elif operacion == "/":
   resultado = primer_numero / segundo_numero
    
else:
   print("Operación no válida")

if "resultado" in locals():
   print(f"El resultado es: {resultado}")