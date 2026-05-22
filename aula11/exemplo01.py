import pandas as pd

# dicionário
dados = {
    'cargos': ['assistente', 'auxiliar', 'gerente'],
    'salários': [2500, 1800, 7500]
}

print('\nInformações dos Funcionários: ')
print(30 * '-')
print(dados)
print(dados['cargos'])
print(dados['salários'])
print(dados['salários'][2])

# Pandas:
# ----------------------------------------------------
print('\nDATAFRAME (PANDAS): ')
print(30 * '-')
df_dados = pd.DataFrame(dados)
print(df_dados)
print(df_dados['cargos']) # séries
print(df_dados['salários'].sum())
print(df_dados['salários'].max())
print(df_dados['salários'].min())
print(df_dados['salários'].median())
print(df_dados['salários'].mean())
