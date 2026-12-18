from mon_application.models import Commune
from django.contrib.gis.utils import LayerMapping
from pathlib import Path 

layer_mapping = {
    "nom": "NOM_COMM",
    "poly": "POLYGON",
}

communes_shp = Path(__file__).parent / 'data' / 'Com_dept_Thies' / 'Limites_communes_thies.shp'

def run():
    print('Chargement des communes ...')
    LayerMapping(Commune, communes_shp, layer_mapping, transform=True).save(strict=False)
