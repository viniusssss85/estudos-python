notas = [7.5, 8.0, 6.5, 9.0]

soma = 0
for nota in notas:
    soma = soma + nota

media = soma / len(notas)
print (f"Media da turma: {media:.1f}")

if media >= 7:
    print("Turma aprovada!")
else:
    print("Turma em recuperacao")