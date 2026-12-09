'''Verificacoes de qualidade (so olha, nunca altera os dados).'''
from .configuracao import COL_ID, DOMINIOS, BMI_MIN, BMI_MAX


class ValidadorDados:
    '''Procura ausentes, repetidos, codigos fora do dominio e extremos.'''

    def __init__(self, logger):
        self.log = logger

    def inspecionar(self, df):
        '''Registra os problemas no log e devolve um dicionario com as contagens.'''
        rel = {}
        ausentes = df.isna().sum()
        rel['ausentes'] = ausentes[ausentes > 0].to_dict()
        rel['id_repetido'] = int(df[COL_ID].duplicated().sum())
        rel['linhas_identicas'] = int(df.duplicated().sum())
        sem_id = [c for c in df.columns if c != COL_ID]
        rel['iguais_sem_considerar_id'] = int(df.duplicated(subset=sem_id).sum())
        rel['fora_dominio'] = {}
        for col, dominio in DOMINIOS.items():
            qtd = int((df[col].notna() & ~df[col].isin(dominio)).sum())
            if qtd:
                rel['fora_dominio'][col] = qtd
        fora = df['BMI'].notna() & ((df['BMI'] < BMI_MIN) | (df['BMI'] > BMI_MAX))
        rel['bmi_fora_da_faixa'] = int(fora.sum())
        for chave, valor in rel.items():
            self.log.info('Inspecao | %s: %s', chave, valor)
        return rel