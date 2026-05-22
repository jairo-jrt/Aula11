import pandas as pd

filmes = {
    'Título': ['A Noiva', 'Jumanji', 'Contato'],
    'Ano': [2000, 2010, 2020],
    'Gênero': ['Comédia', 'Aventura', 'Ficção']
}

print('\nDATAFRAME (PANDAS): ')
print(30 * '-')
df_filmes = pd.DataFrame(filmes)
print(df_filmes)
print(df_filmes['Título'])
print(df_filmes['Ano'])
print(df_filmes['Gênero'])


