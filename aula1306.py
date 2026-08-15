numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))
operador = input("Digite o operador(+,-,* ou /): ")

if operador == "+":
    resultado = numero1 + numero2
    print(resultado) 

elif operador == "-":
    resultado = numero1 - numero2
    print(resultado) 

elif operador == "*":
    resultado = numero1 * numero2
    print(resultado) 

elif operador == "/":
    resultado = numero1 / numero2
    print(resultado) 

else:
    print("Não foi possível calcular :( ")

    
