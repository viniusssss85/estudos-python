nome = input("Qual e o seu nome?")
peso = float(input("Seu peso em kg: "))
altura =float(input("Sua altura em metros: "))

imc = peso / (altura ** 2)
print(f"{nome}, seu IMC e {imc:.1f}")

if imc < 18.5:
    print("Classificacao: abaixo do peso")
elif imc < 25:
    print("Classificacao: peso normal")
elif imc < 30:
    print("Classificacao: sobrepeso")
else:
    print("Classificacao: obesidade")