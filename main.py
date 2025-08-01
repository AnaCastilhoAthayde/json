import json

dados = {
    "nome": "Ana",
    "idade": 17,
    "email": "castilho@email.com",
    "ativo": True,
    "interesses": ["Python", "Dados", "Machine Learning"]
    }


with open("dados.json", "w", encoding="utf-8") as arquivo:
    json.dump(dados, arquivo, ensure_ascii=False,indent=4)