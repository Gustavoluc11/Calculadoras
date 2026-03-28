while True:

    # Usuário digita a expressão

    expr = input("\nDigite uma expressão (ex: 2 + 5) ou 'sair': ")


    # Condição de saída

    if expr.lower() == "sair":
        print("Encerrando...")
        break

    try:

        # Separa os elementos da expressão

        partes = expr.split()


        # número operador número

        num1 = float(partes[0])
        operador = partes[1]
        num2 = float(partes[2])


        # Verifica qual operação fazer

        if operador == "+":
            print("Resultado:", num1 + num2)

        elif operador == "-":
            print("Resultado:", num1 - num2)

        elif operador == "*":
            print("Resultado:", num1 * num2)

        elif operador == "/":
            if num2 == 0:
                print("Erro: divisão por zero!")
            else:
                print("Resultado:", num1 / num2)

        else:
            print("Operador inválido!")

    except:
        print("Expressão inválida!")