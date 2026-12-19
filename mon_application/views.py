from django.shortcuts import get_object_or_404, render

from mon_application.models import Etablissement

from .forms import EtablissementForm

from django.shortcuts import redirect

from .forms import EtablissementModelForm



def etablissement_list(request):
    etablissements = Etablissement.objects.select_related('categorie')
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = get_object_or_404(Etablissement.objects.select_related('categorie'), id=id)
    return render(request, 'detail_etablissement.html', {'etablissement': etablissement})


def home(request):
    return render(request, 'home.html')

"""def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementForm(request.POST)
        if form.is_valid():
            nom= form.cleaned_data['nom']
            categorie= form.cleaned_data['categorie']
            etablissement = Etablissement(nom=nom, categorie=categorie)
            etablissement.save()
            return redirect('etablissement_list')
    else:
        form= EtablissementForm()

    return render(request, 'creer_etablissement.html', {'form': form})
"""

def creer_etablissement(request):
    if request.method =='POST':
        form= EtablissementModelForm(request.POST)
        if form.is_valid():
            etablissement=form.save()
            return redirect('etablissement_list')
    else:
        form=EtablissementModelForm()

    return render(request,'creer_etablissement.html', {'form':form})

def carte(request):
    return render(request, "carte.html")
