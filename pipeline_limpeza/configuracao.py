'''Constantes do projeto e configuracao do log.'''
import logging
from pathlib import Path

COL_ID = 'id_registro_didatico'
COL_ALVO = 'HeartDiseaseorAttack'
SEMENTE = 42
PROPORCAO_TESTE = 0.20

# Dominios documentados em Anotacoes_Saude_Cardiovascular.docx
BINARIAS = ['HighBP', 'HighChol', 'CholCheck', 'Smoker', 'Stroke', 'PhysActivity',
            'Fruits', 'Veggies', 'HvyAlcoholConsump', 'AnyHealthcare', 'NoDocbcCost',
            'DiffWalk', 'Sex']
DOMINIOS = {c: {0, 1} for c in BINARIAS}
DOMINIOS.update({
    'Diabetes': {0, 1, 2},
    'GenHlth': set(range(1, 6)),
    'MentHlth': set(range(0, 31)),
    'PhysHlth': set(range(0, 31)),
    'Age': set(range(1, 14)),
    'Education': set(range(1, 7)),
    'Income': set(range(1, 9)),
})

# SUA DECISAO: faixa plausivel de BMI (justifique em docs/decisoes_limpeza.md)
BMI_MIN, BMI_MAX = 12, 98


def configurar_log(caminho='logs/pipeline.log'):
    '''Cria o logger que escreve no arquivo e na tela.'''
    Path(caminho).parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger('pipeline')
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    formato = logging.Formatter('%(asctime)s | %(levelname)s | %(message)s')
    for h in (logging.FileHandler(caminho, mode='w', encoding='utf-8'), logging.StreamHandler()):
        h.setFormatter(formato)
        logger.addHandler(h)
    return logger