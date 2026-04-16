from database import carregar_dados, salvar_dados

ARQ_ALUNOS = "alunos.bin"
ARQ_TURMAS = "turmas.bin"
ARQ_DISCIPLINAS = "disciplinas.bin"

def menu_principal():
    while True:
        print("\n--- SISTEMA ESCOLAR ---")
        print("1. Gerenciar Alunos")
        print("2. Gerenciar Turmas")
        print("3. Gerenciar Disciplinas")
        print("4. Vincular Aluno a Turma")
        print("5. Vincular Disciplina a Turma")
        print("0. Sair")
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1': crud_alunos()
        elif opcao == '2': crud_turmas()
        elif opcao == '3': crud_disciplinas()
        elif opcao == '4': vincular_aluno_turma()
        elif opcao == '5': vincular_disciplina_turma()
        elif opcao == '0': break
        else: print("Opção inválida!")


def crud_alunos():
    alunos = carregar_dados(ARQ_ALUNOS)
    nome = input("Nome do Aluno: ")
    alunos.append({"nome": nome, "turma": None})
    salvar_dados(ARQ_ALUNOS, alunos)
    print(f"Aluno {nome} cadastrado!")


def crud_disciplinas():
    disciplinas = carregar_dados(ARQ_DISCIPLINAS)
    nome = input("Nome da Disciplina: ")
    disciplinas.append({"nome": nome})
    salvar_dados(ARQ_DISCIPLINAS, disciplinas)
    print(f"Disciplina {nome} cadastrada!")


def crud_turmas():
    turmas = carregar_dados(ARQ_TURMAS)
    nome = input("Nome da Turma (ex: 101): ")
    turmas.append({"nome": nome, "disciplinas": []})
    salvar_dados(ARQ_TURMAS, turmas)
    print(f"Turma {nome} criada!")


def vincular_aluno_turma():
    alunos = carregar_dados(ARQ_ALUNOS)
    turmas = carregar_dados(ARQ_TURMAS)
    
    if not alunos or not turmas:
        print("Certifique-se de ter alunos e turmas cadastrados.")
        return

    print("\nAlunos disponíveis:", [a['nome'] for a in alunos])
    nome_aluno = input("Digite o nome do aluno: ")
    print("Turmas disponíveis:", [t['nome'] for t in turmas])
    nome_turma = input("Digite o nome da turma: ")

    for aluno in alunos:
        if aluno['nome'] == nome_aluno:
            aluno['turma'] = nome_turma
            salvar_dados(ARQ_ALUNOS, alunos)
            print(f"{nome_aluno} agora está na turma {nome_turma}!")
            return
    print("Aluno não encontrado.")

def vincular_disciplina_turma():
    turmas = carregar_dados(ARQ_TURMAS)
    disciplinas = carregar_dados(ARQ_DISCIPLINAS)
    
    print("Turmas:", [t['nome'] for t in turmas])
    nome_t = input("Selecione a Turma: ")
    print("Disciplinas:", [d['nome'] for d in disciplinas])
    nome_d = input("Selecione a Disciplina: ")

    for t in turmas:
        if t['nome'] == nome_t:
            if nome_d not in t['disciplinas']:
                t['disciplinas'].append(nome_d)
                salvar_dados(ARQ_TURMAS, turmas)
                print("Disciplina vinculada com sucesso!")
                return
    print("Erro ao vincular.")

if __name__ == "__main__":
    menu_principal()