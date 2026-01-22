# 📋 QUICK START - SPOTIFY DISTRIBUÍDO



Sistema de música distribuído com:
- ✅ Gateway roteador
- ✅ 3 microsserviços
- ✅ Cliente interativo
- ✅ RabbitMQ para comunicação
- ✅ RPC para sincronização



```bash
pip install pika
rabbitmq-server
python iniciar_sistema.py
```

Pronto! Gateway está funcionando.

## 📱 MENU DO CLIENTE

```
1. Buscar música      → Digite "queen"
2. Ver histórico      → Lista suas músicas
3. Listar playlists   → Suas playlists
4. Criar playlist     → Nome da playlist
5. Limpar histórico   → Limpa tudo
0. Sair               → Sai
```

## 🔄 COMO FUNCIONA

```
Cliente
  ↓ (envio)
Gateway (roteador)
  ↓ (direcionamento)
Serviço (processamento)
  ↓ (resposta)
Cliente
  ↓ (exibição)
Resultado!
```

## 📁 ARQUIVOS PRINCIPAIS

```
gateway.py           → Roteador central
services/catalogo.py → Busca de músicas
client_completo.py   → Interface do usuário
messaging.py         → Sistema de mensagens
```

## 🧪 TESTE RÁPIDO

1. Iniciar sistema (veja acima)
2. Aguardar "Aguardando requisições" em todos os terminais
3. Buscar "queen" no cliente
4. Ver resultado: "Bohemian Rhapsody" ✅

## 💡 CONCEITOS

- **Gateway**: Centraliza requisições
- **RPC**: Chamada remota síncrona
- **UUID**: Identificador único
- **Fila**: RabbitMQ para mensagens
- **Microsserviço**: Serviço independente

## 🔧 REQUISITOS

```
Python 3.x
RabbitMQ
pika (pip install pika)
```
