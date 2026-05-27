import os
from datetime import datetime
import pandas as pd
from jinja2 import Environment, FileSystemLoader


def _celulas_problematicas(df, resultados):
    """Mapeia {indice_linha: {coluna: classe_css}} para destacar células no relatório."""
    celulas = {}

    # células nulas
    for coluna in resultados['nulos']:
        for idx in df[df[coluna].isna()].index:
            celulas.setdefault(idx, {})[coluna] = 'nulo'

    # outliers
    for coluna, info in resultados['outliers'].items():
        for idx in info['indices']:
            celulas.setdefault(idx, {})[coluna] = 'outlier'

    # duplicatas: destaca linha inteira sem sobrescrever marcações mais específicas
    for idx in resultados['duplicatas']['indices']:
        for coluna in df.columns:
            celulas.setdefault(idx, {}).setdefault(coluna, 'duplicata')

    # tipos misturados
    for coluna, info in resultados['tipos_misturados'].items():
        for idx in info['indices']:
            celulas.setdefault(idx, {})[coluna] = 'tipo_misto'

    return celulas


def gerar_relatorio(df, resultados, arquivo_origem='', caminho_saida='relatorio.html'):
    """Gera relatório HTML com Jinja2 mostrando todos os problemas encontrados."""
    templates_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
    env = Environment(loader=FileSystemLoader(templates_dir))
    template = env.get_template('relatorio.html')

    celulas = _celulas_problematicas(df, resultados)

    # prepara linhas como lista de (indice, dict_valores) com NaN substituído por string vazia
    linhas = [
        (idx, {col: ('' if pd.isna(val) else val) for col, val in row.items()})
        for idx, row in df.iterrows()
    ]

    total_problemas = (
        sum(resultados['nulos'].values()) +
        sum(info['total'] for info in resultados['outliers'].values()) +
        resultados['duplicatas']['total'] +
        sum(info['total'] for info in resultados['tipos_misturados'].values())
    )

    html = template.render(
        arquivo=arquivo_origem,
        data_analise=datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
        total_linhas=len(df),
        total_colunas=len(df.columns),
        total_problemas=total_problemas,
        resultados=resultados,
        colunas=df.columns.tolist(),
        linhas=linhas,
        celulas=celulas,
    )

    with open(caminho_saida, 'w', encoding='utf-8') as f:
        f.write(html)

    print(f'Relatório salvo em: {caminho_saida}')


def salvar_csv_limpo(df, resultados, caminho='dados_limpos.csv'):
    """Gera versão limpa do CSV removendo duplicatas e linhas com outliers extremos."""
    indices_remover = set()

    # marca duplicatas para remoção (mantém primeira ocorrência)
    mascara_dup = df.duplicated(keep='first')
    indices_remover.update(df[mascara_dup].index.tolist())

    # remove linhas com outliers
    for info in resultados['outliers'].values():
        indices_remover.update(info['indices'])

    df_limpo = df.drop(index=list(indices_remover)).reset_index(drop=True)
    df_limpo.to_csv(caminho, index=False, encoding='utf-8-sig')

    removidas = len(df) - len(df_limpo)
    print(f'CSV limpo salvo em: {caminho} ({len(df_limpo)} linhas, {removidas} removidas)')
