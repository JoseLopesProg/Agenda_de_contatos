from rich import print
from classes import Contato, Agenda
import os

def main():
    agenda = Agenda()
    agenda.carregar_dados("agenda.json")

    while True:
        print("\nAgenda de Contatos")
        print("1. Adicionar contato")
        print("2. Listar contatos")
        print("3. Buscar contato")
        print("4. Remover contato")
        print("5. Editar contato")
        print("6. Alternar favorito")
        print("7. Listar favoritos")
        print("8. Sair")

        opcao = input("Escolha uma opção: ")
        os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após adicionar um contato

        if opcao == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            email = input("Email: ")
            try:
                contato = Contato(nome, telefone, email)
                agenda.adicionar_contato(contato)
                print(f"[green]Contato {nome} adicionado com sucesso![/green]")
                input("Pressione Enter para continuar...")  # Pausa para o usuário ver a mensagem
                os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após adicionar um contato
            except ValueError as e:
                print(f"[red]{e}[/red]")

        elif opcao == "2":
            contatos = agenda.listar_contatos()
            if contatos:
                for contato in contatos:
                    favorito_status = " (Favorito)" if contato.favorito else ""
                    print(f"Nome: {contato.nome}, Telefone: {contato.telefone}, Email: {contato.email}{favorito_status}")
            else:
                print(f"[red]Nenhum contato encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após listar contatos

        elif opcao == "3":
            nome = input("Digite o nome do contato que deseja buscar: ")
            contato = agenda.buscar_contato(nome)
            if contato:
                favorito_status = " (Favorito)" if contato.favorito else ""
                print(f"Nome: {contato.nome}, Telefone: {contato.telefone}, Email: {contato.email}{favorito_status}")
            else:
                print(f"[red]Contato {nome} não encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após adicionar um contato

        elif opcao == "4":
            nome = input("Digite o nome do contato que deseja remover: ")
            if agenda.remover_contato(nome):
                print(f"[green]Contato {nome} removido com sucesso![/green]")
            else:
                print(f"[red]Contato {nome} não encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após remover um contato

        elif opcao == "5":
            nome = input("Digite o nome do contato que deseja editar: ")
            novo_nome = input("Novo nome (deixe em branco para não alterar): ")
            novo_telefone = input("Novo telefone (deixe em branco para não alterar): ")
            novo_email = input("Novo email (deixe em branco para não alterar): ")
            if agenda.editar_contato(nome, novo_nome or None, novo_telefone or None, novo_email or None):
                print(f"[green]Contato {nome} editado com sucesso![/green]")
            else:
                print(f"[red]Contato {nome} não encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após editar um contato

        elif opcao == "6":
            nome = input("Digite o nome do contato que deseja alternar o favorito: ")
            if agenda.alternar_favorito(nome):
                print(f"[green]Contato {nome} teve seu status de favorito alterado com sucesso![/green]")
            else:
                print(f"[red]Contato {nome} não encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após alternar o favorito

        elif opcao == "7":
            favoritos = agenda.listar_favoritos()
            if favoritos:
                for contato in favoritos:
                    print(f"Nome: {contato.nome}, Telefone: {contato.telefone}, Email: {contato.email} (Favorito)")
            else:
                print(f"[red]Nenhum contato favorito encontrado.[/red]")
            input("Pressione Enter para continuar...")
            os.system('cls' if os.name == 'nt' else 'clear')  # Limpa a tela após listar favoritos

        elif opcao == "8":
            agenda.salvar_dados("agenda.json")
            print("Saindo da agenda. Dados salvos.")
            break

if __name__ == "__main__":
    main()