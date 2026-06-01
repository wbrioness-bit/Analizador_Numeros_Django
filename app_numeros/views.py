from django.shortcuts import render


def inicio(request):

    contexto = {}

    if request.method == "POST":

        datos = request.POST.get("numeros")

        try:

            lista = list(map(int, datos.split(",")))

            suma = sum(lista)
            promedio = suma / len(lista)
            mayor = max(lista)
            menor = min(lista)

            pares = list(filter(lambda x: x % 2 == 0, lista))
            impares = list(filter(lambda x: x % 2 != 0, lista))

            cuadrados = list(map(lambda x: x**2, lista))

            mayores_que_3 = list(filter(lambda x: x > 3, lista))

            contexto = {
                "suma": suma,
                "promedio": promedio,
                "mayor": mayor,
                "menor": menor,
                "pares": pares,
                "impares": impares,
                "cuadrados": cuadrados,
                "extra": mayores_que_3,
            }

        except ValueError:

            contexto["error"] = "Ingrese únicamente números separados por comas."

    return render(request, "index.html", contexto)