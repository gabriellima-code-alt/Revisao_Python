alunos = []

for i in range(3):
     
    nome = (input("\n\nDigite o nome do Aluno: "))
    nota1 = float(input("Digite a 1° nota dele:"))
    nota2 = float(input("Digite a 2° nota dele: "))

    aluno = {
        "nome": nome,
        "nota1": nota1,
        "nota2": nota2
    }
    alunos.append(aluno)

for aluno in alunos:
    print(f"\nNome: {aluno['nome']}")

    media = (aluno['nota1'] + aluno['nota2']) / 2
    print(f"Média Final: {media}")
    
    if media >= 7:
        print("Situação: Aprovado")
    elif media >= 5:
        print("Situação: Recuperação")
    else:
        print("Situação: Reprovado")


