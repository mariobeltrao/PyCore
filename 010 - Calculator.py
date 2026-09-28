def op():
    print("+")
    print("-")
    print("*")
    print("/")


def add(n1, n2):
    return n1 + n2


def sub(n1, n2):
    return n1 - n2


def mult(n1, n2):
    return n1 * n2


def div(n1, n2):
    return n1 / n2


n1 = float(input("Type your first number: "))

calc = "y"

while calc == "y":

    op()

    operacao = input("Pick up an operation:")
    n2 = float(input("Type the next number: "))

    if operacao == "+":
        resultado = add(n1, n2)

    elif operacao == "-":
        resultado = sub(n1, n2)

    elif operacao == "*":
        resultado = mult(n1, n2)

    elif operacao == "/":
        resultado = div(n1, n2)

    print("Result:", resultado)

    continuar = input("Do you want to make another operation (y/n): ")

    n1 = resultado
