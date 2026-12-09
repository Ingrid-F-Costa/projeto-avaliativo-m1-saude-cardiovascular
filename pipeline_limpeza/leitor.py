'''Leitura do CSV bruto.'''
import pandas as pd


class LeitorDados:
    '''Le o arquivo CSV e registra o tamanho da tabela.'''

    def __init__(self, caminho, logger):
        self.caminho = caminho
        self.log = logger

    def ler(self):
        '''Le o CSV e devolve um DataFrame. Nao altera o arquivo original.'''
        self.log.info('Lendo arquivo: %s', self.caminho)
        df = pd.read_csv(self.caminho)
        self.log.info('Leitura concluida: %d linhas e %d colunas', *df.shape)
        return df