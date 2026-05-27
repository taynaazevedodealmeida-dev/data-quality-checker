import pandas as pd
import numpy as np


def detectar_nulos(df):
    """Retorna dicionário com contagem de nulos por coluna (apenas colunas com nulos)."""
    nulos = df.isnull().sum()
    return {col: int(count) for col, count in nulos.items() if count > 0}


def detectar_outliers(df):
    """Detecta outliers em colunas numéricas usando o método IQR (1.5x)."""
    resultado = {}
    colunas_numericas = df.select_dtypes(include=[np.number]).columns

    for coluna in colunas_numericas:
        serie = df[coluna].dropna()
        if len(serie) < 4:
            continue

        q1 = serie.quantile(0.25)
        q3 = serie.quantile(0.75)
        iqr = q3 - q1

        if iqr == 0:
            continue

        limite_inf = q1 - 1.5 * iqr
        limite_sup = q3 + 1.5 * iqr

        mascara = (df[coluna] < limite_inf) | (df[coluna] > limite_sup)
        outliers = df[coluna][mascara & df[coluna].notna()]

        if not outliers.empty:
            resultado[coluna] = {
                'total': len(outliers),
                'indices': outliers.index.tolist(),
                'valores': [round(v, 2) for v in outliers.tolist()],
                'limite_inferior': round(limite_inf, 2),
                'limite_superior': round(limite_sup, 2),
            }

    return resultado


def detectar_duplicatas(df):
    """Retorna total de linhas duplicadas e seus índices (todas as ocorrências marcadas)."""
    mascara = df.duplicated(keep=False)
    duplicatas = df[mascara]
    return {
        'total': int(mascara.sum()),
        'indices': duplicatas.index.tolist(),
    }


def detectar_tipos_misturados(df):
    """Detecta colunas com mistura real: algumas células numéricas e outras textuais."""
    resultado = {}

    for coluna in df.select_dtypes(include='object').columns:
        serie = df[coluna].dropna()
        convertido = pd.to_numeric(serie, errors='coerce')

        sucessos = int(convertido.notna().sum())
        falhas_mask = convertido.isna()
        falhas = int(falhas_mask.sum())

        # só é "misturado" quando há células numéricas E textuais na mesma coluna
        if sucessos > 0 and falhas > 0:
            resultado[coluna] = {
                'total': falhas,
                'indices': falhas_mask[falhas_mask].index.tolist(),
                'valores': serie[falhas_mask].tolist(),
            }

    return resultado


def analisar_tudo(df):
    """Executa todas as análises de qualidade e retorna resultado consolidado."""
    return {
        'nulos': detectar_nulos(df),
        'outliers': detectar_outliers(df),
        'duplicatas': detectar_duplicatas(df),
        'tipos_misturados': detectar_tipos_misturados(df),
    }
