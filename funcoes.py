def calcular_media(notas):
    soma = 0
    for nota in notas:
        soma = soma + nota
    media = soma / len(notas)
    return media

notas_turma_a = [7.5, 8.0, 6.5, 9.0]
notas_turma_b = [5.0, 6.0, 4.5, 7.0]

media_a = calcular_media(notas_turma_a)
media_b = calcular_media(notas_turma_b)

print(f"Media da turma A: {media_a:.1f}")
print(f"Media da turma B: {media_b:.1f}")

def calcular_imc(peso, altura):
    imc = peso / (altura ** 2)
    return imc

imc_exemplo = calcular_imc(80, 1.75)
print(f"IMC de exemplo: {imc_exemplo:.1f}")