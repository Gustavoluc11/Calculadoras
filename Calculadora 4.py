# Função que define a prioridade dos operadores

def prioridade(op):
    if op in ("+", "-"):
        return 1
    elif op in ("*", "/"):
        return 2
    return 0


# Função que aplica a operação

def aplicar_operacao(a, b, op):
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            raise ZeroDivisionError
        return a / b


# Função principal que resolve a expressão

def calcular(expressao):
    numeros = []   # pilha de números
    operadores = []  # pilha de operadores

    i = 0
    while i < len(expressao):

        # Ignora espaços

        if expressao[i] == " ":
            i += 1
            continue

        # Se for número, monta o número completo

        if expressao[i].isdigit() or expressao[i] == ".":
            num = ""
            while i < len(expressao) and (expressao[i].isdigit() or expressao[i] == "."):
                num += expressao[i]
                i += 1
            numeros.append(float(num))
            continue

        # Se for parêntese abrindo

        elif expressao[i] == "(":
            operadores.append(expressao[i])

        # Se for parêntese fechando

        elif expressao[i] == ")":

            # Resolve tudo até encontrar "("

            while operadores and operadores[-1] != "(":
                b = numeros.pop()
                a = numeros.pop()
                op = operadores.pop()
                numeros.append(aplicar_operacao(a, b, op))
            operadores.pop()  # remove "("

        # Se for operador

        elif expressao[i] in "+-*/":

            # Resolve operadores com maior prioridade antes

            while (operadores and prioridade(operadores[-1]) >= prioridade(expressao[i])):
                b = numeros.pop()
                a = numeros.pop()
                op = operadores.pop()
                numeros.append(aplicar_operacao(a, b, op))

            operadores.append(expressao[i])

        i += 1

    # Resolve o que sobrou

    while operadores:
        b = numeros.pop()
        a = numeros.pop()
        op = operadores.pop()
        numeros.append(aplicar_operacao(a, b, op))

    return numeros[0]


# Loop principal

while True:
    expr = input("\nDigite uma expressão (ou 'sair'): ")

    if expr.lower() == "sair":
        print("Encerrando...")
        break

    try:
        resultado = calcular(expr)
        print("Resultado:", resultado)

    except ZeroDivisionError:
        print("Erro: divisão por zero!")

    except:
        print("Expressão inválida!")