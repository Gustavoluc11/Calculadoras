# Loop para o programa rodar

while True:
    print("\n=== CALCULADORA ===")
    print("1: soma")
    print("2: subtração")
    print("3: multiplicação")
    print("4: divisão")
    print("0: sair")

    # Usuário escolhe uma opção

    opcao = input("Escolha uma opção: ")

    # Opção sair

    if opcao == "0":
        print("Encerrando...")
        break

    # Confere se a opção é válida

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida!")
        continue  # volta pro início do loop

    try:

        # Entrada dos números

        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

    except ValueError:

        # Caso o usuário digite algo inválido

        print("Entrada inválida!")
        continue


    # Estrutura para escolher a operação

    if opcao == "1":
        print("Resultado:", num1 + num2)

    elif opcao == "2":
        print("Resultado:", num1 - num2)

    elif opcao == "3":
        print("Resultado:", num1 * num2)

    elif opcao == "4":

        # Tratamento de divisão por zero

        if num2 == 0:
            print("Erro: divisão por zero!")
        else:
            print("Resultado:", num1 / num2)
