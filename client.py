from messaging import MessagingSystem
import os


msg_system = MessagingSystem()

def exibir_tabela(dados):
    print("-" * 60)
    print(f"{'ID':<5} | {'ARTISTA':<20} | {'MÚSICA':<30}")
    print("-" * 60)
    
    for m in dados:
        print(f"{m['id']:<5} | {m['artista']:<20} | {m['titulo']:<30}")
    
    print("-" * 60)
    print("\n")

while True:
    os.system('cls' if os.name == 'nt' else 'clear')
    print("=== SPOTIFY DISTRIBUÍDO (CLIENTE) ===")
    
    busca = input("Digite o nome da música ou artista (ou 'sair'): ")

    if busca.lower() == 'sair':
        break

    print(f"\nBuscando...")
    
    resposta = msg_system.call_rpc('fila_gateway', {
        "servico": "catalogo",
        "acao": "buscar", 
        "termo": busca
    })

    if resposta['status'] == 'sucesso':
        musicas = resposta['musicas']
        if musicas:
            print(f"Músicas encontradas ({len(musicas)}):")
            exibir_tabela(musicas)
        else:
            print("Nenhuma música encontrada com esse nome.")
    else:
        print(f"{resposta.get('msg')}")
    
    input("Pressione Enter para buscar novamente...")