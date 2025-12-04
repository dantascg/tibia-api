from .tibia_service import get_character
from django.shortcuts import render   

def character_search(request):
    """
    esta função busca o charname armazenado no URL pelo navegador e 
    apresenta na search.html com base nos dados do dicionário tibia_data.
    se o charname não for existente
    """
    query = request.GET.get('charname') # query = consulta

    if query: ## se na consulta tem dados, ele faz o processo de busca
        tibia_data = get_character(request.GET.get('charname')) ## .GET e .get são diferentes!!
    else: ## se não tem ele retorna tudo vazio
        tibia_data = None
    return render(request, 'search.html', {'dados': tibia_data})