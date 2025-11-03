

def cadastrar_produto():
    print("\n--- CADASTRAR PRODUTO ---")
    try:
        codigo = int(input("Código do produto: "))
        if codigo in codigos_cadastrados:
            print(" Código já cadastrado!")
            return

        nome = input("Nome do produto: ").strip().title()
        preco = float(input("Preço do produto (R$): "))
        quantidade = int(input("Quantidade em estoque: "))

        # Escolha de categoria
        print("\nCategorias disponíveis:")
        for i, cat in enumerate(categorias, start=1):
            print(f"{i} - {cat}")

        cat_index = int(input("Escolha a categoria (1 a 4): "))
        if not (1 <= cat_index <= len(categorias)):
            print(" Categoria inválida!")
            return

        categoria = categorias[cat_index - 1]

        produto = {
            "codigo": codigo,
            "nome": nome,
            "preco": preco,
            "quantidade": quantidade,
            "categoria": categoria
        }

        produtos.append(produto)
        codigos_cadastrados.add(codigo)
        print(f" Produto '{nome}' cadastrado com sucesso!")

    except ValueError:
        print(" Entrada inválida! Tente novamente.")

def listar_produtos():
    print("\n--- LISTA DE PRODUTOS ---")
    if not produtos:
        print(" Nenhum produto cadastrado.")
        return

    for p in produtos:
        print(f"Código: {p['codigo']} | Nome: {p['nome']} | "
              f"Preço: R${p['preco']:.2f} | Quantidade: {p['quantidade']} | "
              f"Categoria: {p['categoria']}")

def buscar_produto():
    print("\n--- BUSCAR PRODUTO ---")
    try:
        codigo = int(input("Informe o código do produto: "))
        for p in produtos:
            if p["codigo"] == codigo:
                print(f"\nProduto encontrado:")
                print(f"Nome: {p['nome']}")
                print(f"Preço: R${p['preco']:.2f}")
                print(f"Quantidade: {p['quantidade']}")
                print(f"Categoria: {p['categoria']}")
                return
        print(" Produto não encontrado.")
    except ValueError:
        print(" Entrada inválida!")

def atualizar_produto():
    print("\n--- ATUALIZAR PRODUTO ---")
    try:
        codigo = int(input("Informe o código do produto: "))
        for p in produtos:
            if p["codigo"] == codigo:
                print(f"Produto atual: {p['nome']} (R${p['preco']:.2f})")

                novo_preco = float(input("Novo preço (ou -1 p/ manter): "))
                nova_qtd = int(input("Nova quantidade (ou -1 p/ manter): "))

                if novo_preco != -1:
                    p["preco"] = novo_preco
                if nova_qtd != -1:
                    p["quantidade"] = nova_qtd

                print(" Produto atualizado com sucesso!")
                return
        print(" Produto não encontrado.")
    except ValueError:
        print(" Entrada inválida!")

def excluir_produto():
    print("\n--- EXCLUIR PRODUTO ---")
    try:
        codigo = int(input("Informe o código do produto: "))
        for p in produtos:
            if p["codigo"] == codigo:
                produtos.remove(p)
                codigos_cadastrados.remove(codigo)
                print(f" Produto '{p['nome']}' removido com sucesso!")
                return
        print(" Produto não encontrado.")
    except ValueError:
        print(" Entrada inválida!")

# --------------------------------------------
# Menu principal
# --------------------------------------------
while True:
    print("\n===== MENU PRINCIPAL =====")
    print("1 - Cadastrar produto")
    print("2 - Listar produtos")
    print("3 - Buscar produto")
    print("4 - Atualizar produto")
    print("5 - Excluir produto")
    print("0 - Sair")

    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        cadastrar_produto()
    elif opcao == "2":
        listar_produtos()
    elif opcao == "3":
        buscar_produto()
    elif opcao == "4":
        atualizar_produto()
    elif opcao == "5":
        excluir_produto()
    elif opcao == "0":
        print(" Saindo do sistema. Até logo!")
        break
    else:
        print(" Opção inválida! Escolha novamente.")