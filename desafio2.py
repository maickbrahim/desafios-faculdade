# Desafio 2 - CASE (match-case)
# Criar um menu com 4 operações matemáticas e executar a escolhida

print("===== MENU =====")
print("1 - Soma")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")

opcao = int(input("Escolha uma operação (1 a 4): "))
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))

match opcao:
    case 1:
        resultado = num1 + num2
        print(f"{num1} + {num2} = {resultado}")
    case 2:
        resultado = num1 - num2
        print(f"{num1} - {num2} = {resultado}")
    case 3:
        resultado = num1 * num2
        print(f"{num1} * {num2} = {resultado}")
    case 4:
        if num2 == 0:
            print("Erro: divisão por zero não é permitida.")
        else:
            resultado = num1 / num2
            print(f"{num1} / {num2} = {resultado}")
    case _:
        print(f"Opção {opcao} inválida! Escolha um número entre 1 e 4.")
