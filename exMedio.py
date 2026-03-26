# Exercício — Nível Médio
# Leia a nota de um aluno e mostre:
# Se a nota for maior ou igual a 6 → "Aprovado"
# Se a nota for maior ou igual a 5 e menor que 6 → "Recuperação"
# Senão → "Reprovado"

nota = float(input("Digite sua nota: "))

if nota >= 6:
    print("Aprovado")
elif nota >= 5:
    print("Recuperação")
else:
    print("Reprovado")