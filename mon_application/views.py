import json

from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render

from mon_application.models import Commune, Etablissement

from .forms import EtablissementForm, EtablissementModelForm


def home(request):
    return render(request, 'home.html')


def etablissement_list(request):
    etablissements = Etablissement.objects.select_related('categorie')
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = get_object_or_404(
        Etablissement.objects.select_related('categorie'), id=id
    )
    return render(request, 'detail_etablissement.html', {'etablissement': etablissement})


"""def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementForm(request.POST)
        if form.is_valid():
            nom = form.cleaned_data['nom']
            categorie = form.cleaned_data['categorie']
            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementForm()

    return render(request, 'creer_etablissement.html', {'form': form})
"""


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()

    return render(request, 'creer_etablissement.html', {'form': form})


def carte(request):
    return render(request, "carte.html")


def geojson_data(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }

    # On ne garde que les établissements qui ont une géométrie
    etablissements = (
        Etablissement.objects
        .select_related('categorie', 'commune')
        .filter(geom__isnull=False)
    )

    for eta in etablissements:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": eta.nom,
                "categorie_nom": eta.categorie.nom if eta.categorie else "",
                "commune_nom": eta.commune.nom if eta.commune else "",
            },
            "geometry": {
                "type": "Point",
                "coordinates": [eta.geom.x, eta.geom.y]
            }
        })

    return JsonResponse(geojson, json_dumps_params={"ensure_ascii": False})


def communes_geojson(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }

    communes = Commune.objects.filter(poly__isnull=False)

    for commune in communes:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": commune.nom,
            },
            # .geojson donne une chaîne JSON : on la convertit en dictionnaire
            "geometry": json.loads(commune.poly.geojson)
        })

    return JsonResponse(geojson, json_dumps_params={"ensure_ascii": False})