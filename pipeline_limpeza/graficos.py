'''Graficos da inspecao.'''
from pathlib import Path
import matplotlib
matplotlib.use('Agg')  # salva em arquivo sem abrir janela
import matplotlib.pyplot as plt
import seaborn as sns


class GeradorGraficos:
    '''Gera e salva os graficos da Fase 1 em saidas/.'''

    def __init__(self, pasta, logger):
        self.pasta = Path(pasta)
        self.log = logger

    def gerar(self, df):
        '''Cria 3 graficos: alvo, BMI e faixas de idade.'''
        self.pasta.mkdir(parents=True, exist_ok=True)
        for nome, funcao in (('alvo', self._alvo), ('bmi', self._bmi), ('idade', self._idade)):
            fig, ax = plt.subplots(figsize=(7, 4))
            funcao(df, ax)
            fig.tight_layout()
            fig.savefig(self.pasta / f'grafico_{nome}.png', dpi=120)
            plt.close(fig)
            self.log.info('Grafico salvo: grafico_%s.png', nome)

    def _alvo(self, df, ax):
        sns.countplot(data=df, x='HeartDiseaseorAttack', ax=ax)
        ax.set_title('Distribuicao da variavel alvo')

    def _bmi(self, df, ax):
        sns.histplot(df['BMI'].dropna(), bins=60, ax=ax)
        ax.set_title('Distribuicao de BMI (dados brutos)')

    def _idade(self, df, ax):
        sns.countplot(data=df[df['Age'].notna()], x='Age', ax=ax)
        ax.set_title('Faixas etarias (codigo 1 a 13; 99 e invalido)')