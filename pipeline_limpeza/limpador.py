'''Limpeza: regras fixas (do dicionario) e regras aprendidas (so no treino).'''
import numpy as np
import pandas as pd
from .configuracao import COL_ID, DOMINIOS, BMI_MIN, BMI_MAX


class LimpadorDados:
    '''Aplica as decisoes registradas em docs/decisoes_limpeza.md.'''

    def __init__(self, logger):
        self.log = logger
        self.regras_imputacao = {}  # preenchido por ajustar(); vem so do treino

    def remover_copias_exatas(self, df):
        '''Remove linhas 100% identicas (mesmo id e respostas). Mantem a primeira.'''
        antes = len(df)
        df = df.drop_duplicates(keep='first').reset_index(drop=True)
        self.log.info('Copias exatas removidas: %d (de %d para %d)', antes - len(df), antes, len(df))
        return df

    def invalidar_codigos(self, df):
        '''Troca codigos fora do dominio e BMI impossivel por NaN (nao inventa valor).'''
        df = df.copy()
        for col, dominio in DOMINIOS.items():
            mask = df[col].notna() & ~df[col].isin(dominio)
            if mask.any():
                self.log.warning('Codigos invalidos em %s: %d viraram NaN', col, mask.sum())
                df.loc[mask, col] = np.nan
        mask = df['BMI'].notna() & ((df['BMI'] < BMI_MIN) | (df['BMI'] > BMI_MAX))
        self.log.warning('BMI fora de [%d, %d]: %d viraram NaN', BMI_MIN, BMI_MAX, mask.sum())
        df.loc[mask, 'BMI'] = np.nan
        return df

    def ajustar(self, treino):
        '''Aprende mediana (numericas) e moda (categoricas) usando SOMENTE o treino.'''
        for col in treino.columns:
            if col == COL_ID or treino[col].isna().sum() == 0:
                continue
            if col in ('BMI', 'MentHlth', 'PhysHlth'):
                self.regras_imputacao[col] = float(treino[col].median())
            else:
                self.regras_imputacao[col] = float(treino[col].mode().iloc[0])
        self.log.info('Regras aprendidas no treino: %s', self.regras_imputacao)

    def aplicar(self, df, nome):
        '''Preenche ausentes com as regras aprendidas no treino (vale para treino e teste).'''
        df = df.copy()
        for col, valor in self.regras_imputacao.items():
            qtd = int(df[col].isna().sum())
            df[col] = df[col].fillna(valor)
            self.log.info('[%s] %s: %d ausentes preenchidos com %s', nome, col, qtd, valor)
        return df

    def padronizar_tipos(self, df):
        '''Converte colunas de codigo para inteiro pequeno; registra o que falhar.'''
        df = df.copy()
        for col in DOMINIOS:
            convertida = pd.to_numeric(df[col], errors='coerce')
            falhas = int(convertida.isna().sum())
            if falhas:
                self.log.error('Conversao falhou em %s: %d valores', col, falhas)
            else:
                df[col] = convertida.astype('int8')
        return df

    def criar_coluna_derivada(self, df):
        '''Soma MentHlth e PhysHlth. Nao sao dias distintos; pode chegar a 60.'''
        df = df.copy()
        df['soma_dias_saude_nao_boa'] = df['MentHlth'] + df['PhysHlth']
        return df