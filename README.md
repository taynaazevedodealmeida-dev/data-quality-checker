# Data Quality Checker

Ferramenta Python que analisa arquivos CSV, detecta automaticamente problemas de qualidade de dados e gera um relatório HTML interativo com os dados problemáticos destacados e uma versão limpa do arquivo pronta para uso.

---

## Problema de negócio

**40% dos projetos de IA no Brasil falham por dados de baixa qualidade.**

Antes de treinar modelos ou construir dashboards, analistas e engenheiros gastam horas inspecionando planilhas à procura de valores nulos, outliers, duplicatas e colunas com tipos inconsistentes. Este processo manual é lento, sujeito a erros e difícil de repetir.

O `data-quality-checker` automatiza essa etapa em segundos: você aponta um CSV, ele detecta todos os problemas, gera um relatório visual navegável e entrega um arquivo já limpo para a próxima etapa do pipeline.

---

## Tecnologias

| Tecnologia | Uso |
|---|---|
| **Python 3.14** | Linguagem principal |
| **pandas** | Leitura, manipulação e análise do CSV |
| **scipy** | Detecção de outliers pelo método IQR |
| **Jinja2** | Renderização do relatório HTML a partir de template |

---

## Instalação e uso em 3 comandos

```bash
# 1. Instalar dependências
pip install -r requirements.txt

# 2. Rodar a análise no seu arquivo
python main.py seu_arquivo.csv

# 3. Abrir o relatório gerado
start relatorio.html        # Windows
# open relatorio.html       # macOS
# xdg-open relatorio.html   # Linux
```

Os arquivos de saída são criados na mesma pasta onde o comando for executado:
- `relatorio.html` — relatório visual com todos os problemas destacados por cor
- `dados_limpos.csv` — arquivo com duplicatas removidas e tipos corrigidos

---

## Exemplo de saída

Análise do arquivo `dados_teste.csv` (20 linhas × 9 colunas):

```
====================================================
   RESUMO DA ANÁLISE DE QUALIDADE DE DADOS
====================================================
  Total de linhas analisadas: 20

  Valores nulos (9 células):
    - quantidade: 2 nulo(s)
    - preco_unitario: 1 nulo(s)
    - total: 4 nulo(s)
    - vendedor: 2 nulo(s)

  Outliers detectados por IQR:
    - preco_unitario: 3 outlier(s)
      Faixa esperada: [-263.75, 510.25]
      Valores: 9999.99, 750.0, 9999.99
    - total: 2 outlier(s)
      Faixa esperada: [-395.62, 1109.38]
      Valores: 9999.99, 9999.99

  Linhas duplicadas: 4
    Índices: 2, 6, 8, 15

  Tipos misturados:
    - quantidade: 1 valor(es) não numérico(s): ['dez']
====================================================
```

O relatório HTML gerado exibe os mesmos dados em cards visuais e uma tabela com cada célula problemática destacada por categoria:

| Problema | Quantidade | Destaque |
|---|---|---|
| Linhas analisadas | 20 | — |
| Colunas | 9 | — |
| Células nulas | 9 | Vermelho |
| Colunas com outliers | 2 | Laranja |
| Linhas duplicadas | 4 | Roxo |
| Tipos misturados | 1 | Amarelo |

---

## Estrutura do projeto

```
data-quality-checker/
├── main.py              # Ponto de entrada: lê o CSV e orquestra a análise
├── analyzer.py          # Detecção de nulos, outliers, duplicatas e tipos
├── reporter.py          # Geração do HTML e exportação do CSV limpo
├── templates/
│   └── relatorio.html   # Template Jinja2 do relatório
├── dados_teste.csv      # CSV de exemplo com 20 linhas e problemas propositais
└── requirements.txt
```

---

## Como funciona a detecção de outliers

Outliers são identificados pelo método **IQR (Interquartile Range)**:

```
limite_inferior = Q1 − 1.5 × IQR
limite_superior = Q3 + 1.5 × IQR
```

Valores fora dessa faixa são sinalizados no relatório. O fator `1.5` segue a convenção de Tukey e é aplicado apenas em colunas numéricas.
