import sys
import pandas as pd
from analyzer import analisar_tudo
from reporter import gerar_relatorio, salvar_csv_limpo


def imprimir_resumo(resultados, total_linhas):
    """Exibe resumo dos problemas encontrados no terminal."""
    print('\n' + '=' * 52)
    print('   RESUMO DA ANÁLISE DE QUALIDADE DE DADOS')
    print('=' * 52)
    print(f'  Total de linhas analisadas: {total_linhas}')

    nulos = resultados['nulos']
    if nulos:
        total_nulos = sum(nulos.values())
        print(f'\n  Valores nulos ({total_nulos} células):')
        for col, qtd in nulos.items():
            print(f'    - {col}: {qtd} nulo(s)')

    outliers = resultados['outliers']
    if outliers:
        print(f'\n  Outliers detectados por IQR:')
        for col, info in outliers.items():
            print(f'    - {col}: {info["total"]} outlier(s)')
            print(f'      Faixa esperada: [{info["limite_inferior"]}, {info["limite_superior"]}]')
            print(f'      Valores: {info["valores"]}')

    dup = resultados['duplicatas']
    if dup['total'] > 0:
        print(f'\n  Linhas duplicadas: {dup["total"]}')
        print(f'    Índices: {dup["indices"]}')

    tipos = resultados['tipos_misturados']
    if tipos:
        print(f'\n  Tipos misturados:')
        for col, info in tipos.items():
            print(f'    - {col}: {info["total"]} valor(es) não numérico(s): {info["valores"]}')

    print('=' * 52 + '\n')


def main():
    if len(sys.argv) < 2:
        print('Uso: python main.py <arquivo.csv>')
        sys.exit(1)

    arquivo = sys.argv[1]

    try:
        df = pd.read_csv(arquivo, encoding='utf-8-sig')
    except FileNotFoundError:
        print(f'Erro: arquivo não encontrado — {arquivo}')
        sys.exit(1)
    except Exception as e:
        print(f'Erro ao ler o arquivo: {e}')
        sys.exit(1)

    print(f'\nAnalisando: {arquivo} ({len(df)} linhas, {len(df.columns)} colunas)...')

    resultados = analisar_tudo(df)
    imprimir_resumo(resultados, len(df))
    gerar_relatorio(df, resultados, arquivo_origem=arquivo)
    salvar_csv_limpo(df, resultados)


if __name__ == '__main__':
    main()
