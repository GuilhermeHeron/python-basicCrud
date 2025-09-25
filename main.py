from user_manager import UserManager

def print_menu():
    print("\n=== Sistema de gerenciamento ===")
    print("1. Registrar")
    print("2. Login")
    print("3. Trocar Senha")
    print("4. Trocar Username")
    print("5. Desconectar")
    print("6. Sair")
    print("===========================")

def main():
    user_manager = UserManager()
    
    while True:
        print_menu()
        choice = input("Coloque sua escolha (1-6): ")
        
        if choice == "1":
            username = input("Coloque um username: ")
            password = input("Coloque uma senha: ")
            if user_manager.register(username, password):
                print("Sucesso ao registrar!")
            else:
                print("Falha ao registrar!")
                
        elif choice == "2":
            username = input("Seu username: ")
            password = input("Sua senha: ")
            if user_manager.login(username, password):
                print("Login realizado com sucesso!")
            else:
                print("Username ou senha incorretos!")
                
        elif choice == "3":
            if not user_manager.current_user:
                print("Por favor, faça o login primeiro!")
                continue
            new_password = input("Enter new password: ")
            if user_manager.change_password(new_password):
                print("Senha alterada com sucesso!")
            else:
                print("Falha ao mudar a senha!")
                
        elif choice == "4":
            if not user_manager.current_user:
                print("Por favor, faça o login primeiro!")
                continue
            new_username = input("Enter new username: ")
            if user_manager.change_username(new_username):
                print("Username alterado com sucesso!")
            else:
                print("Falha ao mudar o username!")
                
        elif choice == "5":
            if not user_manager.current_user:
                print("Você não está logado!")
            else:
                user_manager.logout()
                print("Desconectado com sucesso!")
                
        elif choice == "6":
            print("Até a próxima :)")
            break
            
        else:
            print("Escolha invalida! Por favor tente novamente.")

if __name__ == "__main__":
    main()