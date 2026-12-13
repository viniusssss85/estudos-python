def contar_vogais(texto):
    vogais = "aeiou"
    total = 0
    for letra in texto.lower():
        if letra in vogais:
            total = total + 1
    return total

frase = input("Digite uma frase: ")
resultado = contar_vogais(frase)
print(f"A frase tem {resultado} vogais.")