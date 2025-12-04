import requests

def get_character(charname):
    """
    esta função faz um request no tibia data e
    traduz a response pra json, retornando os dados do char
    """
    url = f"https://api.tibiadata.com/v4/character/{charname}"
    response = requests.get(url)
    data = response.json()
    return data