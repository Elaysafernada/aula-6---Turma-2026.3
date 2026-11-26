for i in range(10):
    nome = input(f"Digite o nome do {i+1}º aluno: ")
    nota = float(input(f"Digite a nota do {i+1}º aluno: "))
    match nota:
        case n if n >= 9 and n <=10:
                print(f"Nome: {nome}\nNota: {nota} \nConceito A - Excelente")
        case n if n >= 7 and n <9:
                print(f"Nome: {nome}\nNota: {nota} \nConceito B - Bom")
        case n if n >= 5 and n < 7:
                print(f"Nome: {nome}\nNota: {nota} \nConceito C - Regular")
        case n if n <5 and n >= 0:
                print(f"Nome: {nome}\nNota: {nota} \nConceito D - Reprovado")
        case _:
                print("Nota invalida") 
             