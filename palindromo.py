palavra = input("Digite uma palavra ")
palavra = palavra.lower() .strip()

if palavra == palavra[::-1]:
    print(f"{palavra} e um palidromo!")
else:
    print(f"{palavra} nao e um palidromo.")