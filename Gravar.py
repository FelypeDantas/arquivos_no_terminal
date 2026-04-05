import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# ================= UTIL =================

def caminho(nome):
    return os.path.join(BASE_DIR, nome)


# ================= ARQUIVO =================

def escrever_arquivo(nome_arquivo, conteudo, modo="w"):
    try:
        with open(caminho(nome_arquivo), modo, encoding="utf-8") as arquivo:
            arquivo.write(conteudo.strip() + "\n")
        print(f"✅ '{nome_arquivo}' salvo com sucesso!")
    except Exception as erro:
        print(f"❌ Erro ao escrever no arquivo: {erro}")


def ler_arquivo(nome_arquivo):
    try:
        with open(caminho(nome_arquivo), "r", encoding="utf-8") as arquivo:
            conteudo = arquivo.read().strip()
            return conteudo if conteudo else "📭 Arquivo vazio."
    except FileNotFoundError:
        return "⚠️ Arquivo ainda não existe."
    except Exception as erro:
        return f"❌ Erro ao ler arquivo: {erro}"


# ================= INPUT =================

def capturar_multilinha():
    print("✍️ Digite seu texto (linha vazia para finalizar):")
    linhas = []
    while True:
        linha = input()
        if linha == "":
            break
        linhas.append(linha)
    return "\n".join(linhas)


def escolher_nome_arquivo():
    while True:
        nome = input("📄 Nome do arquivo (sem extensão): ").strip()
        if nome:
            return nome + ".txt"
        print("⚠️ Nome inválido!")


# ================= MENU =================

def menu():
    print("\n" + "=" * 35)
    print("📂 BLOCO DE NOTAS (MODO TERMINAL)")
    print("=" * 35)
    print("1 - ✏️ Novo arquivo (Salvar como...)")
    print("2 - ➕ Adicionar em arquivo existente")
    print("3 - 📖 Ler arquivo")
    print("4 - 🚪 Sair")
    print("=" * 35)


def listar_arquivos():
    arquivos = [f for f in os.listdir(BASE_DIR) if f.endswith(".txt")]
    return arquivos


def escolher_arquivo_existente():
    arquivos = listar_arquivos()
    if not arquivos:
        print("📭 Nenhum arquivo encontrado.")
        return None

    print("📂 Arquivos disponíveis:")
    for i, arq in enumerate(arquivos, 1):
        print(f"{i} - {arq}")

    try:
        escolha = int(input("👉 Escolha o número: ")) - 1
        return arquivos[escolha]
    except:
        print("⚠️ Escolha inválida!")
        return None


# ================= MAIN =================

def main():
    while True:
        menu()
        opcao = input("👉 Escolha uma opção: ").strip()

        if opcao == "1":
            nome = escolher_nome_arquivo()
            texto = capturar_multilinha()
            escrever_arquivo(nome, texto, "w")

        elif opcao == "2":
            nome = escolher_arquivo_existente()
            if nome:
                texto = capturar_multilinha()
                escrever_arquivo(nome, texto, "a")

        elif opcao == "3":
            nome = escolher_arquivo_existente()
            if nome:
                print("\n📖 Conteúdo do arquivo:\n")
                print(ler_arquivo(nome))

        elif opcao == "4":
            print("👋 Encerrando programa...")
            break

        else:
            print("⚠️ Opção inválida!")


if __name__ == "__main__":
    main()
