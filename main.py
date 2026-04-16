
import funcoes

def menu():
    while True:
        print("\n" + "="*30)
        print("      SISTEMA ESCOLAR")
        print("="*30)
        print("1. Cadastrar Aluno")
        print("2. Cadastrar Turma")
        print("3. Cadastrar Disciplina")
        print("4. Vincular Aluno a Turma")
        print("5. Vincular Disciplina a Turma") # Adicionei esta!
        print("0. Sair")
        print("-"*30)
        
        opcao = input("Escolha uma opção: ")
        
        if opcao == '1':
            funcoes.crud_alunos()
        elif opcao == '2':
            funcoes.crud_turmas()
        elif opcao == '3':
            funcoes.crud_disciplinas()
        elif opcao == '4':
            funcoes.vincular_aluno_turma()
        elif opcao == '5':
            funcoes.vincular_disciplina_turma() 
        elif opcao == '0':
            print("Sistema encerrado. Até logo!")
            break
        else:
            print("Opção inválida! Tente novamente.")

if __name__ == "__main__":
    menu()