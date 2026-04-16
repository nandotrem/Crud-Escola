import pickle
import os

def salvar_dados(nome_arquivo, dados):
    with open(nome_arquivo, 'wb') as f:
        pickle.dump(dados, f)

def carregar_dados(nome_arquivo):
    if not os.path.exists(nome_arquivo):
        return []
    with open(nome_arquivo, 'rb') as f:
        try:
            return pickle.load(f)
        except EOFError:
            return []