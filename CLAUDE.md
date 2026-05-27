# data-quality-checker

## O que este projeto faz
Ferramenta Python que recebe um arquivo CSV, detecta problemas de qualidade de dados automaticamente e gera um relatório HTML com os problemas encontrados e uma versão limpa do arquivo.

## Problema de negócio que resolve
40% das empresas brasileiras falham em projetos de IA por causa de dados fragmentados e sem qualidade. Esta ferramenta automatiza a detecção desses problemas.

## Stack
- Python 3.14
- pandas
- jinja2
- scipy (para detecção de outliers)

## Padrões de código
- Comentários em português
- Funções pequenas com responsabilidade única
- Sempre incluir exemplos de uso no README

## Comandos
- Rodar: python main.py dados.csv
- Instalar dependências: pip install -r requirements.txt
