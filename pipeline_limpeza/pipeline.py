'''Classe que coordena todas as etapas.'''
from .configuracao import configurar_log
from .leitor import LeitorDados
from .validador import ValidadorDados
from .limpador import LimpadorDados
from .divisor import DivisorTreinoTeste
from .exportador import ExportadorDados
from .graficos import GeradorGraficos


class PipelineLimpeza:
    '''Executa: ler, inspecionar, limpar, dividir, ajustar no treino e exportar.'''

    def __init__(self, csv_bruto='dados/brutos/dataset_indicadores_cardiovasculares.csv'):
        self.log = configurar_log()
        self.leitor = LeitorDados(csv_bruto, self.log)
        self.validador = ValidadorDados(self.log)
        self.limpador = LimpadorDados(self.log)
        self.divisor = DivisorTreinoTeste(self.log)
        self.exportador = ExportadorDados('dados/processados', self.log)
        self.graficos = GeradorGraficos('saidas', self.log)

    def executar(self):
        '''Roda a pipeline completa do CSV bruto aos arquivos limpos.'''
        self.log.info('=== INICIO DA PIPELINE ===')
        df = self.leitor.ler()
        self.validador.inspecionar(df)
        self.graficos.gerar(df)
        df = self.limpador.remover_copias_exatas(df)
        df = self.limpador.invalidar_codigos(df)
        treino, teste = self.divisor.dividir(df)
        self.limpador.ajustar(treino)          # aprende SO no treino
        treino = self.limpador.aplicar(treino, 'treino')
        teste = self.limpador.aplicar(teste, 'teste')   # mesmas regras
        treino = self.limpador.criar_coluna_derivada(self.limpador.padronizar_tipos(treino))
        teste = self.limpador.criar_coluna_derivada(self.limpador.padronizar_tipos(teste))
        self.exportador.salvar(treino, teste)
        self.exportador.conferir()
        self.log.info('=== FIM DA PIPELINE ===')