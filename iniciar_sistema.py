import os
import sys
import time


def main():
    print("="*50)
    print("🚀 INICIANDO SISTEMA DISTRIBUÍDO")
    print("="*50)

    python_exec = sys.executable
    
    if " " in python_exec:
        python_exec = f'"{python_exec}"'

    comandos = [
        ("Gateway", "gateway.py"),
        ("Catalogo", "services/catalogo.py"),
        ("Historico", "services/historico.py"),
        ("Playlists", "services/playlists.py"),
        ("CLIENTE", "client_completo.py")
    ]

    for titulo, script in comandos:
        print(f"Abrindo {titulo}...")
        comando_windows = f'start "{titulo}" cmd /k {python_exec} {script}'
        
        os.system(comando_windows)
        time.sleep(1)

    print("\n✅ Tudo aberto! Verifique as novas janelas.")

if __name__ == "__main__":
    main()