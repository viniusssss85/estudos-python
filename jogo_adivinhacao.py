import random


def jogar():
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    palpite = 0

    print("Pensei em um numero de 1 a 100. Tente adivinhar!")

    while palpite != numero_secreto:
        palpite = int(input("Seu palpite: "))
        tentativas = tentativas + 1

        if palpite < numero_secreto:
            print("Maior! Tente um numero maior.")
        elif palpite > numero_secreto:
            print("Menor! Tente um numero menor.")
        else:
            print(f"Acertou! O numero era {numero_secreto}.")
            print(f"Voce precisou de {tentativas} tentativas.")


jogar()
