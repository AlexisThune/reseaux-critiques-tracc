# Points de convergence — réseaux critiques et climat à +4 °C

> 🚧 En construction.

Où un même aléa climatique, projeté sur la trajectoire de référence TRACC, expose-t-il simultanément
le réseau électrique, le réseau ferré et les câbles sous-marins ? Démonstration de méthode en données
ouvertes, agrégée sur une grille hexagonale, sur la zone de Marseille.

**Exposition ≠ vulnérabilité** : cette analyse ne mesure ni la fragilité des ouvrages, ni les
redondances des réseaux, ni les dispositifs de secours des opérateurs.

## Le cas du réseau électrique : faisable, mais non souhaitable

En 2026, RTE a retiré la géolocalisation de ses lignes et postes de ses jeux de données ouverts,
« pour des raisons de sécurité publique ». Seuls les attributs restent publiés : tension, état et département.

Techniquement, il serait possible de reconstituer ce réseau à partir d'OpenStreetMap, où les
lignes à haute tension sont cartographiées par des bénévoles. **Ce projet ne le fait pas,
délibérément.** Contourner le choix d'un opérateur d'infrastructure critique irait à l'encontre
de l'esprit de la directive européenne sur la résilience des entités critiques (CER), que ce
travail entend précisément servir. L'électricité n'est donc traitée qu'à une maille agrégée,
sans aucun tracé.

Cette tension entre la transparence, que réclament l'adaptation et le débat public, et la sécurité,
qui conduit à masquer les ouvrages, fait partie des résultats de ce travail.

## Reproduire
```bash
make setup
make all
```
