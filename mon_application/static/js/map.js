const data = {
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": { "nom": "bibliotheque" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9636778, 14.7911593]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "UFR SES" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9621997, 14.7916562]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "UFR SI" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9617378, 14.7908299]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "IUT" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9624421, 14.7903777]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "Rectorat" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9600863, 14.7915054]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "Administration SI" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9610968, 14.7913659]
      }
    },
    {
      "type": "Feature",
      "properties": { "nom": "Laboratoires" },
      "geometry": {
        "type": "Point",
        "coordinates": [-16.9611949, 14.7920693]
      }
    }
  ]
};


const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');

    const couleurs = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div style={background:"white"}>
                <span style="
                    display:inline-block;
                    width:12px;
                    height:12px;
                    border-radius:50%;
                    background:${couleurs[categorie]};
                    margin-right:8px;
                "></span>
                ${categorie}
            </div>
        `;
    }

    return div;
};


////////////////////////////////////////////////////
// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};

// Style des limites de communes
const styleCommune = (feature) => {
    return {
        fillColor: '#f2c14e',
        weight: 2,
        opacity: 1,
        color: '#555555',
        dashArray: '4',
        fillOpacity: 0.15
    };
};

window.addEventListener('map:init', function(e) {
    const detail = e.detail;
    const map = detail.map;
    const lc = map.layerscontrol;

    // Couche UIDT
    const data_GeoJSON = L.geoJSON(data, {
        onEachFeature : function (feature, layer) {
            const nom = feature.properties.nom;
            layer.bindPopup('<b>' + nom + '</b>');
        }
    } ).addTo(map);
    lc.addOverlay(data_GeoJSON,"UIDT");

    // Limites des communes
    fetch("/mon_application/communes/")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP " + response.status);
      return response.json();
    })
    .then(data => {
      const communes = L.geoJSON(data, {
                style: styleCommune,
                onEachFeature: function (feature, layer) {
                    const nom = feature.properties.nom;
                    layer.bindPopup(`<b>${nom}</b>`);
                }
      });
      communes.addTo(map);
      communes.bringToBack(); // les communes restent sous les points
      lc.addOverlay(communes, 'Communes');
    })
    .catch(error => console.error("Erreur de chargement des communes :", error));

    // Établissements
    fetch("/mon_application/geojson/")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP " + response.status);
      return response.json();
    })
    .then(data => {
      const etaBlissement = L.geoJSON(data, {
                pointToLayer(feature, latlng) {
                    return L.circleMarker(latlng, styleFunction(feature));
                },
                onEachFeature: function (feature, layer) {
                    const p = feature.properties;
                    layer.bindPopup(`<b>${p.nom}</b><br>${p.categorie_nom}<br>${p.commune_nom}`);
                }
      });
      etaBlissement.addTo(map);
      lc.addOverlay(etaBlissement, 'Établissements');
      if (etaBlissement.getLayers().length > 0) {
          map.fitBounds(etaBlissement.getBounds());
      }
      legend.addTo(map);
    })
    .catch(error => console.error("Erreur de chargement des établissements :", error));
});