'''Divisao em treino e teste.'''
from sklearn.model_selection import train_test_split
from .configuracao import COL_ALVO, SEMENTE, PROPORCAO_TESTE


class DivisorTreinoTeste:
    '''Divide 80/20 com semente fixa e estratificando pelo alvo.'''

    def __init__(self, logger):
        self.log = logger

    def dividir(self, df):
        '''Devolve (treino, teste). Chamar so depois de remover copias exatas.'''
        treino, teste = train_test_split(
            df, test_size=PROPORCAO_TESTE, random_state=SEMENTE, stratify=df[COL_ALVO])
        self.log.info('Divisao: treino=%d | teste=%d', len(treino), len(teste))
        for nome, parte in (('treino', treino), ('teste', teste)):
            self.log.info('Proporcao do alvo no %s: %.4f', nome, parte[COL_ALVO].mean())
        return treino.reset_index(drop=True), teste.reset_index(drop=True)