from django.shortcuts import render
from django.http import HttpResponse

from django.shortcuts import render

def conversorview(request):
    resultado = ""

    fatores = {
        "km": 1000,
        "m": 1,
        "cm": 0.01,
        "mm": 0.001,
        "in": 0.0254
    }

    if request.method == "POST":
        valororigem = float(request.POST.get("valororigem"))
        unidademedida = request.POST.get("unidademedida")
        unidadedestino = request.POST.get("unidadedestino")

        if unidademedida and unidadedestino:
            resultado = (valororigem * fatores[unidademedida]) / fatores[unidadedestino]
            resultado = round(resultado, 2)

    return render(request, "conversor.html", {
        "resultado": resultado
    })