class ArrayList:
    def __init__(self):
        self.dados = []
    
    def adicionar(self, valor):
        self.dados.append(valor)

    def remover(self, indice):
        self.dados.pop(indice)
    
    def obter(self, indice):
        return self.dados[indice]
    
    def tamanho(self):
        return len(self.dados)


class Atendimento:
    def __init__(self, nome, telefone, cpf, dataAtendimento):
        self.nome = nome
        self.telefone = telefone
        self.cpf = cpf
        self.dataAtendimento = dataAtendimento

    def __str__(self):
        return f"Nome: {self.nome} || Telefone: {self.telefone} || CPF: {self.cpf} || Data: {self.dataAtendimento}"


class ListaAtendimentos:
    def __init__(self):
        self.atendimentos = ArrayList()
        
    def adicionar(self, nome, telefone, cpf, dataAtendimento):
        atendimento = Atendimento(nome, telefone, cpf, dataAtendimento)
        self.atendimentos.adicionar(atendimento)
    
    def listar(self):
        for i in range(self.atendimentos.tamanho()):
            print(f"{i}. {self.atendimentos.obter(i)}")

    def remover(self, indice):
        if 0 <= indice < self.atendimentos.tamanho():
            self.atendimentos.remover(indice)
            print("Atendimento removido!")
        else:
            print("Índice inválido.")

    def buscar(self, nome):
        for i in range(self.atendimentos.tamanho()):
            atendimento = self.atendimentos.obter(i)
            if atendimento.nome.lower() == nome.lower():
                print(atendimento)
                return
        print("Atendimento não encontrado.")


def menu():
    lista = ListaAtendimentos()

    # dados iniciais
    lista.adicionar("Joaquim", "65445648", "194.019.184-84", "13/09/2026")
    lista.adicionar("Vitor", "65489785", "064.457.655-67", "29/06/2026")
    lista.adicionar("Mirela", "65445648", "076.664.341-89", "20/05/2026")
    lista.adicionar("Andressa", "65489785", "698.887.123-00", "03/06/2026")

    while True:
        print("\n========== MENU ==========")
        print("1 - Adicionar atendimento")
        print("2 - Listar atendimentos")
        print("3 - Buscar atendimento")
        print("4 - Remover atendimento")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            nome = input("Nome: ")
            telefone = input("Telefone: ")
            cpf = input("CPF: ")
            data = input("Data: ")
            lista.adicionar(nome, telefone, cpf, data)

        elif op == "2":
            print("\n========== Lista ==========")
            lista.listar()

        elif op == "3":
            nome = input("Nome para buscar: ")
            lista.buscar(nome)

        elif op == "4":
            try:
                indice = int(input("Índice para remover: "))
                lista.remover(indice)
            except:
                print("Entrada inválida.")

        elif op == "0":
            print("Saindo...")
            break

        else:
            print("Opção inválida.")



menu()
















