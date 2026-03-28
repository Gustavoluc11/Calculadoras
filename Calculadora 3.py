# Função que calcula a expressão

def calcular (expressao):
    try:

        # respeitando prioridade matemática

        return eval(expressao)

    except ZeroDivisionError:
        return "Erro: divisão por zero!"

    except:
        return "Expressão inválida!"


# Loop principal

while True:
    expr = input("\nDigite uma expressão (ou 'sair'): ")

    if expr.lower() == "sair":
        print("Encerrando...")
        break

    # Chama a função para calcular

    resultado = calcular(expr)

    print("Resultado:", resultado)