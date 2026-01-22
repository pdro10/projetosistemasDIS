from messaging import MessagingSystem
from datetime import datetime

class GatewayAPI:
    def __init__(self):
        self.listener = MessagingSystem()
        self.sender = MessagingSystem()
    
    def processar_requisicao(self, mensagem):
        servico = mensagem.get('servico')
        acao = mensagem.get('acao')
        
        if servico == 'catalogo':
            res = self.sender.call_rpc('fila_catalogo', {'acao': acao, 'termo': mensagem.get('termo', '')})
            if acao == 'buscar' and res.get('status') == 'sucesso':
                for m in res.get('musicas', []):
                    m_hist = {**m, 'data': datetime.now().strftime('%d/%m %H:%M')}
                    self.sender.call_rpc('fila_historico', {'acao': 'adicionar', 'musica': m_hist})
            return res
        
        elif servico == 'historico':
            return self.sender.call_rpc('fila_historico', mensagem)
        
        return {"status": "erro", "msg": "Serviço desativado ou desconhecido"}

    def iniciar(self):
        self.listener.listen_and_reply('fila_gateway', self.processar_requisicao)

if __name__ == "__main__":
    print("=== GATEWAY SIMPLIFICADO RODANDO ===")
    GatewayAPI().iniciar()