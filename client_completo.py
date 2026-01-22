from messaging import MessagingSystem
import os


msg_system = MessagingSystem()

def exibir_tabela(dados, colunas):
    if not dados:
        print("Nenhum resultado encontrado.\n")
        return
    
    larguras = {col: len(col) for col in colunas}
    for item in dados:
        for col in colunas:
            larguras[col] = max(larguras[col], len(str(item.get(col, ""))))
    
    print("-" * (sum(larguras.values()) + len(colunas) * 3 + 1))
    header = " | ".join(f"{col:<{larguras[col]}}" for col in colunas)
    print(header)
    print("-" * (sum(larguras.values()) + len(colunas) * 3 + 1))
    
    for item in dados:
        linha = " | ".join(f"{str(item.get(col, '')):<{larguras[col]}}" for col in colunas)
        print(linha)
    
    print("-" * (sum(larguras.values()) + len(colunas) * 3 + 1))
    print()

def buscar_musica():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=== BUSCAR MÚSICA ===\n")
    
    termo = input("Digite o nome da música ou artista: ").strip()
    if not termo:
        return
    
    print("\nBuscando...")
    resposta = msg_system.call_rpc('fila_gateway', {
        "servico": "catalogo",
        "acao": "buscar",
        "termo": termo
    })
    
    if resposta['status'] == 'sucesso':
        musicas = resposta['musicas']
        if musicas:
            print(f"\nMúsicas encontradas ({len(musicas)}):")
            exibir_tabela(musicas, ['id', 'titulo', 'artista', 'genero'])
        else:
            print("\nNenhuma música encontrada.\n")
    else:
        print(f"Erro: {resposta.get('msg')}\n")
    
    input("Pressione Enter para voltar...")

def ver_historico():
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=== HISTÓRICO DE MÚSICAS ===\n")
    
    resposta = msg_system.call_rpc('fila_gateway', {
        "servico": "historico",
        "acao": "obter"
    })
    
    if resposta['status'] == 'sucesso':
        historico = resposta['historico']
        if historico:
            print(f"Histórico ({len(historico)} músicas):")
            exibir_tabela(historico, ['id', 'titulo', 'artista', 'data'])
        else:
            print("Histórico vazio.\n")
    else:
        print(f"Erro: {resposta.get('msg')}\n")
    
    input("Pressione Enter para voltar...")

def menu_principal():
    while True:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("=" * 50)
        print("🎵 SPOTIFY DISTRIBUÍDO - CLIENTE")
        print("=" * 50)
        print("1. Buscar música")
        print("2. Ver histórico")
        print("3. Sair")
        print("=" * 50)
        
        opcao = input("\nEscolha uma opção: ").strip()
        
        if opcao == '1':
            buscar_musica()
        elif opcao == '2':
            ver_historico()
        elif opcao == '3':
            print("\nAté logo! 👋\n")
            break
        else:
            print("Opção inválida!")
            input("Pressione Enter para continuar...")

if __name__ == "__main__":
    try:
        menu_principal()
    except KeyboardInterrupt:
        print("\n\nSistema interrompido.")
    except Exception as e:
        print(f"Erro: {e}")
