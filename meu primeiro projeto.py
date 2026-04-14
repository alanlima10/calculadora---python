print("=== CALCULADORA ===")
print("1 - Somar")
print("2 - Subtrair")
print("3 - Multiplicar")
print("4 - Dividir")
opcao = input("Escolha uma opção: ")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
if opcao == "1":
    resultado = num1 + num2
    print("Resultado:", resultado)

elif opcao == "2":
    resultado = num1 - num2
    print("Resultado:", resultado)

elif opcao == "3":
    resultado = num1 * num2
    print("Resultado:", resultado)

elif opcao == "4":
    resultado = num1 / num2
    print("Resultado:", resultado)

else:
    print("Opção inválida")
    