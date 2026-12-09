'''Exportacao e conferencia dos arquivos finais.'''
from pathlib import Path
import pandas as pd
from .configuracao import COL_ID, COL_ALVO


class ExportadorDados:
    '''Salva treino e teste em CSV e confere o resultado lendo de volta.'''

    def __init__(self, pasta, logger):
        self.pasta = Path(pasta)
        self.log = logger

    def salvar(self, treino, teste):
        '''Grava treino_limpo.csv e teste_limpo.csv.'''
        self.pasta.mkdir(parents=True, exist_ok=True)
        treino.to_csv(self.pasta / 'treino_limpo.csv', index=False)
        teste.to_csv(self.pasta / 'teste_limpo.csv', index=False)
        self.log.info('Arquivos salvos em %s', self.pasta)

    def conferir(self):
        '''Le os arquivos de volta e verifica alvo, ausentes e ids compartilhados.'''
        tr = pd.read_csv(self.pasta / 'treino_limpo.csv')
        te = pd.read_csv(self.pasta / 'teste_limpo.csv')
        assert COL_ALVO in tr.columns and COL_ALVO in te.columns, 'alvo ausente'
        assert tr.isna().sum().sum() == 0 and te.isna().sum().sum() == 0, 'ainda ha ausentes'
        assert not set(tr[COL_ID]) & set(te[COL_ID]), 'id aparece nos dois conjuntos'
        self.log.info('Conferencia OK | treino=%s | teste=%s', tr.shape, te.shape)