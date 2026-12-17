from django import forms
from .models import Etablissement, Categorie

class EtablissementForm(forms.Form):
    nom = forms.CharField( max_length=180, label="Nom de l'établissement",widget=forms.TextInput(attrs={'class': 'form-control'}))
    categorie = forms.ModelChoiceField(queryset=Categorie.objects.all(), label='Categorie',widget=forms.Select(attrs={'class': 'form-control'}))

class EtablissementModelForm(forms.ModelForm):
    class Meta:
        model= Etablissement
        fields= ['nom','categorie']
        widgets={
            'nom':forms.TextInput(attrs={'class':'form-control', 'placeholder': 'Nom de l\'etablissement'}),
        }

 