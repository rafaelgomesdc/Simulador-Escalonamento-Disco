class Escalonamento:
    qtd_setores = 0
    blocos_para_leitura = []
    ultima_posicao_da_cabeca = 0

    def __init__(self, input_qtd_setores, input_blocos_para_leitura, input_ultima_posicao_da_cabeca):
        self.qtd_setores = input_qtd_setores
        self.blocos_para_leitura = input_blocos_para_leitura

    def fcfs(self):
        """
        O retorno deve ser:
            - Sequencia de blocos acessados;
            - Deslocamento total.
        """
        nova_posicao_da_cabeca = self.ultima_posicao_da_cabeca
        total_blocos_percorridos = 0
        sequencia_blocos_acessados = []

        for i in range(len(self.blocos_para_leitura)):
            bloco_atual = self.blocos_para_leitura[i]
            sequencia_blocos_acessados.append(bloco_atual)
            if nova_posicao_da_cabeca < bloco_atual:
                total_blocos_percorridos += (bloco_atual - nova_posicao_da_cabeca)
            elif nova_posicao_da_cabeca > bloco_atual:
                total_blocos_percorridos += (nova_posicao_da_cabeca - bloco_atual)
            
        