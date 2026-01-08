nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

Operacao = input("Digite a operação desejada (+, -, *, /) ou 3 para encerrar: ")

while Operacao != '3':
    match Operacao:
        case '+':
            media = (nota1 + nota2) / 2
            print(f"A média é: {media}")

        case '-':
            diferenca = abs(nota1 - nota2)
            print(f"A diferença é: {diferenca}")

        case '*':
            produto = nota1 * nota2
            print(f"O produto é: {produto}")

        case '/':
            if nota2 != 0:
                quociente = nota1 / nota2
                print(f"O quociente é: {quociente}")
            else:
                print("Erro: Divisão por zero não é permitida.")

        case _:
            print("Operação inválida.")

    Operacao = input("Digite a operação desejada (+, -, *, /) ou 3 para encerrar: ")

print("Programa encerrado.")
