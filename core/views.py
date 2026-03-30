from django.http import JsonResponse
from .models import RegistroPonto

def api_listar_pontos(request):
    pontos = RegistroPonto.objects.all().values('id', 'funcionario', 'data_hora', 'tipo')
    return JsonResponse(list(pontos), safe=False)

def api_listar_entradas(request):
    entradas = RegistroPonto.objects.filter(tipo='E').values('id', 'funcionario', 'data_hora')
    return JsonResponse(list(entradas), safe=False)

def api_listar_saidas(request):
    saidas = RegistroPonto.objects.filter(tipo='S').values('id', 'funcionario', 'data_hora')
    return JsonResponse(list(saidas), safe=False)
