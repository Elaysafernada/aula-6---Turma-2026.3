contador = 0
elegiveis = 0
while contador <10:
    Nome = input("Digite o nome do candidato: ")
    idade = int(input("Digite a idade do candidato: "))
    if idade >= 18:
        print("Candidato elegivel")
        elegiveis +=1
    else:
        print("Candidato inelegível")
    contador +=1

print(f"candidatos elegiveis: {elegiveis}")
    