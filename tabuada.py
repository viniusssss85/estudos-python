numero = int(input("Tabuada de qual numero? "))

for i in range(1, 11):
    resultado = numero * i
    if resultado % 2 == 0:
        print(f"{numero} x {i} = {resultado}")