# Sistema de biblioteca console
class Livro:
    def __init__(self,titulo,autor):
        self.__titulo = titulo
        self.__autor = autor

        def exibir(self):
            print("Titulo:", self.__titulo)
            print("Autor:", self.__autor)
             
             #gtter-> permite acessar o titulo
        @property
        def titulo(self):
            return self.__titulo
        #setter -> permite alterar o titulo
        @titulo.setter
        def titulo(self, novo_titulo):
            if len(novo_titulo) < 2:
                print("Titulo muito curto")
            else:
                self.__titulo = novo_titulo
    


livros = []








while True:
    print("\n ===Sistema de Biblioteca===")
    print("1- Cadastrar Livros")
    print("2- Listar Livros")
    print("3- Sair")


    opcao = input("Escolha um opção: ")

    if opcao == "1":
        titulo = input("Digite o título do livro: ")
        autor = input("Digite o autor: ")
        ano = input("Digite o ano do livro: ")

        livro = livro(titulo, autor )
        livros.append(livro)

        ano = input("Digite o ano do livro: ")
        arquivo = open("livros.txt", "a")
        arquivo.write(livro.titulo + " - "+ livro.autor+"\n")
        arquivo.close()

        print("Livro cadastrado! ")

    elif opcao == "2":
        arquivo = open("livros.txt", "r")
        livros = arquivo.readlines()
        print("\n === Livros Cadrastrados ===")

        for livro in livros:
            print(livro.strip())
        
        arquivo.close()
   

    elif opcao =="3":
        print("Encerrando o sistema...")
        break
    else:
        print("Opção inválida")