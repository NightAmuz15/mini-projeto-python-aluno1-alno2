alunos = {}
nomes_cadastrados = set()
nomes = {}
while True:
    print("\n=== Menu Principal ===")
    print("1 - Cadastrar aluno")
    print("2 - Registrar notas")
    print("3 - Listar alunos e médias")
    print("4 - Buscar aluno")
    print("5 - Mostrar aprovados e reprovados")
    print("6 - Relatórios")
    print("0 - Sair")
    opcao = input("Digite a opção: ")
    if opcao == '1':
        nome = input("Digite o nome do aluno: ")
        if nome in nomes_cadastrados:
            print("Aluno já cadastrado.")
        else:
            matricula = input("Digite a matrícula do aluno: ")
            if matricula in alunos:
                print("Matrícula já cadastrada.")
            else:
                alunos[matricula] = ()
                nomes_cadastrados.add(nome)
                nomes[matricula] = nome
                print("Aluno cadastrado com sucesso.")
    elif opcao == '2':
        matricula = input("Digite a matrícula do aluno: ")
        if matricula in alunos:
            notas_temp = []
            num_notas = int(input("Quantas notas serão registradas? "))
            for i in range(num_notas):
                nota = float(input(f"Digite a nota {i+1}: "))
                notas_temp.append(nota)
            alunos[matricula] = tuple(notas_temp)
            print("Notas registradas com sucesso.")
        else:
            print("Matrícula não encontrada.")
    elif opcao == '3':
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            print("\nAlunos e médias:")
            for matricula, notas in alunos.items():
                nome = nomes.get(matricula, "")
                if notas:
                    media = sum(notas) / len(notas)
                else:
                    media = 0
                print(f"Matrícula: {matricula}, Nome: {nome}, Notas: {notas}, Média: {media:.2f}")
    elif opcao == '4':
        termo = input("Digite o nome ou matrícula do aluno: ")
        encontrado = False
        if termo in alunos:
            nome = nomes.get(termo, "")
            notas = alunos[termo]
            media = sum(notas) / len(notas) if notas else 0
            print(f"Aluno encontrado - Matrícula: {termo}, Nome: {nome}, Notas: {notas}, Média: {media:.2f}")
            encontrado = True
        if not encontrado:
            for matricula, nome in nomes.items():
                if nome.lower() == termo.lower():
                    notas = alunos.get(matricula, ())
                    media = sum(notas) / len(notas) if notas else 0
                    print(f"Aluno encontrado - Matrícula: {matricula}, Nome: {nome}, Notas: {notas}, Média: {media:.2f}")
                    encontrado = True
                    break
        if not encontrado:
            print("Aluno não encontrado.")
    elif opcao == '5':
        if not alunos:
            print("Nenhum aluno cadastrado.")
        else:
            aprovados = []
            reprovados = []
            for matricula, notas in alunos.items():
                media = sum(notas) / len(notas) if notas else 0
                if media >= 7:
                    aprovados.append(matricula)
                else:
                    reprovados.append(matricula)
            print("\nAlunos aprovados:")
            for matricula in aprovados:
                nome = nomes.get(matricula, "")
                print(f"{matricula} - {nome}")
            print("\nAlunos reprovados:")
            for matricula in reprovados:
                nome = nomes.get(matricula, "")
                print(f"{matricula} - {nome}")
    elif opcao == '6':
        while True:
            print("\n=== Relatórios ===")
            print("1 - Alunos cadastrados")
            print("2 - Médias individuais")
            print("3 - Aprovados e Reprovados")
            print("0 - Voltar")
            rel = input("Escolha o relatório: ")
            if rel == '1':
                if not alunos:
                    print("Nenhum aluno cadastrado.")
                else:
                    print("\nAlunos cadastrados:")
                    for matricula, nome in nomes.items():
                        print(f"{matricula} - {nome}")
            elif rel == '2':
                if not alunos:
                    print("Nenhum aluno cadastrado.")
                else:
                    print("\nMédias individuais:")
                    for matricula, notas in alunos.items():
                        nome = nomes.get(matricula, "")
                        media = sum(notas) / len(notas) if notas else 0
                        print(f"{matricula} - {nome}: Média = {media:.2f}")
            elif rel == '3':
                if not alunos:
                    print("Nenhum aluno cadastrado.")
                else:
                    aprovados = []
                    reprovados = []
                    for matricula, notas in alunos.items():
                        media = sum(notas) / len(notas) if notas else 0
                        if media >= 7:
                            aprovados.append(matricula)
                        else:
                            reprovados.append(matricula)
                    print("\nAlunos aprovados:")
                    for matricula in aprovados:
                        nome = nomes.get(matricula, "")
                        print(f"{matricula} - {nome}")
                    print("\nAlunos reprovados:")
                    for matricula in reprovados:
                        nome = nomes.get(matricula, "")
                        print(f"{matricula} - {nome}")
            elif rel == '0':
                break
            else:
                print("Opção de relatório inválida.")
    elif opcao == '0':
        print("Saindo do sistema.")
        break
    else:
        print("Opção inválida.")
