
import random


def intro():
    print(
        "Bem-vindo ao Adivinhe o Número!\n"
        "Estou pensando em um número de 1 a 100.\n"
    )


def escolha_dificuldade():
    dificuldade = input(
        "Escolha uma dificuldade ('facil' ou 'dificil'): "
    ).lower()

    if dificuldade == "facil":
        tentativas = 10
    elif dificuldade == "dificil":
        tentativas = 5

    return dificuldade, tentativas


def criar_numero_aleatorio():
    numero = random.randint(1, 100)
    return numero


# ----------------------------------------
# INÍCIO DO JOGO
# ----------------------------------------

intro()

dificuldade, tentativas = escolha_dificuldade()

print(f"\nVocê tem {tentativas} tentativas para acertar!\n")

numero_aleatorio = criar_numero_aleatorio()


# ----------------------------------------
# LOOP PRINCIPAL
# ----------------------------------------

for i in range(tentativas):
    palpite = int(input("Digite seu palpite: "))

    tentativa = tentativas

    if palpite > numero_aleatorio:
        print("Seu palpite foi acima do número secreto!")

    elif palpite < numero_aleatorio:
        print("Seu palpite foi abaixo do número secreto!")

    else:
        print("\nParabéns! Você acertou o número!")
        break

    tentativas -= 1

    print(f"Você ainda tem {tentativas} tentativas restantes.\n")


# ----------------------------------------
# FIM DO JOGO
# ----------------------------------------

if tentativas == 0:
    print("Você utilizou todas as suas tentativas. Você perdeu!")
