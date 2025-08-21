from modulos import *

if __name__ == "__main__":
    # Passo 1: Listar Boards e pedir para o usuário escolher um
    boards = listar_boards()
    if not boards:
        print("Erro ao listar boards. Verifique sua chave e token.")
        exit(1)

    print("\nBoards disponíveis:")
    for i, b in enumerate(boards):
        print(f"  {i+1}. Nome: {b['name']} | ID: {b['id']}")

    try:
        escolha_board = int(input("\nDigite o número do board para listar as listas: ")) - 1
        if not (0 <= escolha_board < len(boards)):
            raise ValueError
        board_id = boards[escolha_board]['id']
    except ValueError:
        print("Escolha inválida.")
        exit(1)

    # Passo 2: Listar Listas do board escolhido
    listas = listar_listas(board_id)
    if not listas:
        print("Erro ao listar listas. Confira se o board ID está correto.")
        exit(1)

    print(f"\nListas no board '{boards[escolha_board]['name']}':")
    for i, l in enumerate(listas):
        print(f"  {i+1}. Nome da lista: {l['name']} | ID da lista: {l['id']}")

    try:
        escolha_lista = int(input("\nDigite o número da lista com o card que você deseja alterar: ")) - 1
        if not (0 <= escolha_lista < len(listas)):
            raise ValueError
        lista_id = listas[escolha_lista]['id']
    except ValueError:
        print("Escolha inválida.")
        exit(1)

    # Passo 3: Encontrar e interagir com o card
    nome_card_busca = input("\nDigite o nome exato do card que você deseja alterar: ")
    card_encontrado = encontrar_card_por_nome(lista_id, nome_card_busca)

    if not card_encontrado:
        print(f"❌ Card com o nome '{nome_card_busca}' não encontrado na lista.")
    else:
        print(f"\n✅ Card '{card_encontrado['name']}' encontrado! ID: {card_encontrado['id']}")
        
        # Opções de interação
        print("\nO que você deseja fazer?")
        print("1. Atualizar a descrição do card")
        print("2. Adicionar um comentário")
        print("3. Atualizar a descrição e adicionar um comentário")
        
        escolha_acao = input("Digite o número da sua escolha: ")

        if escolha_acao == '1' or escolha_acao == '3':
            nova_descricao = input("Digite a nova descrição para o card: ")
            atualizar_card(card_encontrado['id'], nova_desc=nova_descricao)
        
        if escolha_acao == '2' or escolha_acao == '3':
            novo_comentario = input("Digite o comentário que você deseja adicionar: ")
            adicionar_comentario(card_encontrado['id'], novo_comentario)