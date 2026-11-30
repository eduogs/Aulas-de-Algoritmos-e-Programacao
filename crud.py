#lista de compras

# CRUD simples de lista de compras

AVISO_VAZIO = "Você não digitou nada, tente novamente."


def ler_texto(mensagem):
    # Lê um texto e repete a leitura enquanto o campo estiver vazio.
    texto = input(mensagem)
    while texto == "":
        print(AVISO_VAZIO)
        texto = input(mensagem)
    return texto


def ler_numero_positivo(mensagem, tipo):
    # Lê um número e só sai do laço (break) quando o dado é válido.
    # "tipo" é int (quantidade) ou float (preço): input() devolve sempre str,
    # então a conversão é feita aqui, com tratamento de ValueError.
    numero = 0
    while True:
        texto = input(mensagem)
        if texto == "":
            print(AVISO_VAZIO)
            continue

        try:
            numero = tipo(texto)
        except ValueError:
            print("Valor inválido, digite um número.")
            continue

        if numero > 0:
            break
        print("O valor precisa ser maior que zero.")
    return numero


def exibir_menu():
    print("")
    print("===== LISTA DE COMPRAS =====")
    print("1 - Adicionar item")
    print("2 - Ver lista")
    print("3 - Atualizar item")
    print("4 - Remover item")
    print("5 - Sair")


def buscar(nomes, busca):
    # Busca linear com variável sentinela (bool).
    # Devolve o índice do primeiro item com esse nome, ou -1 se não existir.
    encontrado = False
    i = 0
    while i < len(nomes) and not encontrado:
        if nomes[i] == busca:
            encontrado = True
        else:
            i += 1

    if encontrado:
        return i
    return -1


def listar(nomes, quantidades, precos):
    if len(nomes) == 0:
        print("A lista está vazia.")
    else:
        for i in range(len(nomes)):
            print(f"- {nomes[i]} (qtd: {quantidades[i]}) - R$ {precos[i]:.2f}")


def adicionar(nomes, quantidades, precos):
    nome = ler_texto("Nome do item: ")
    quantidade = ler_numero_positivo("Quantidade: ", int)
    preco = ler_numero_positivo("Preço (R$): ", float)

    nomes.append(nome)
    quantidades.append(quantidade)
    precos.append(preco)
    print("Item adicionado!")


def atualizar(nomes, quantidades, precos):
    busca = ler_texto("Nome do item que quer atualizar: ")
    i = buscar(nomes, busca)

    if i == -1:
        print("Item não encontrado.")
    else:
        nomes[i] = ler_texto("Novo nome: ")
        quantidades[i] = ler_numero_positivo("Nova quantidade: ", int)
        precos[i] = ler_numero_positivo("Novo preço (R$): ", float)
        print("Item atualizado!")


def remover(nomes, quantidades, precos):
    busca = ler_texto("Nome do item que quer remover: ")
    i = buscar(nomes, busca)

    if i == -1:
        print("Item não encontrado.")
    else:
        # As três listas são paralelas (ligadas só pelo índice), então as três
        # precisam perder o mesmo item. remove(busca) apaga o primeiro valor
        # igual, que é justamente o elemento do índice i.
        quantidades.pop(i)
        precos.pop(i)
        nomes.remove(busca)
        print("Item removido!")


def encerrar(nomes, quantidades, precos):
    # Depois de sair: perguntar se a pessoa comprou tudo.
    resposta = ""
    while resposta != "1" and resposta != "2":
        print("")
        print("Você comprou tudo?")
        print("1 - Sim")
        print("2 - Não")
        resposta = input("Escolha uma opção: ")

        if resposta == "":
            print(AVISO_VAZIO)
        elif resposta != "1" and resposta != "2":
            print("Opção inválida, tente de novo.")

    print("")
    if resposta == "1":
        print("Ok, muito obrigado, até mais!")
    else:
        print("Vamos terminar de comprar!")
        print("")
        listar(nomes, quantidades, precos)


def principal():
    nomes = []
    quantidades = []
    precos = []
    opcao = ""

    while opcao != "5":
        exibir_menu()
        opcao = ler_texto("Escolha uma opção: ")

        if opcao == "1":
            adicionar(nomes, quantidades, precos)
        elif opcao == "2":
            print("")
            listar(nomes, quantidades, precos)
        elif opcao == "3":
            atualizar(nomes, quantidades, precos)
        elif opcao == "4":
            remover(nomes, quantidades, precos)
        elif opcao != "5":
            print("Opção inválida, tente de novo.")

    encerrar(nomes, quantidades, precos)


principal()
