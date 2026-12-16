while True:
    try:
        idade = int(input("Qual e a sua idade? "))
        break
    except ValueError:
        print("Digite apenas numeros, por favor.")

print(f"Voce tem {idade} anos.")