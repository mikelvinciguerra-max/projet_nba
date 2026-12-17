# projet_nba

- détection de profils de joueurs, ressemblance entre les profils, entre n joueurs plus proche (essayer de retrouver les bons postes)
- détection de profil d'équipe selon les années, extérieur/domicile
- évolution des positions des tirs 2pts/3pts selon les années
- essayer de voir si un joueur/équipe a fait les playoffs
- prédiction de victoire 

# Critères pour la détection de joueurs : 
## Attaque
- pts/100 possessions
- nb de tirs
- répartition par zone des tirs
- réussite 3pts
- réussite 2pts
- réussite lancers francs
- BPM offensif
- True Shooting
- taux de paniers assités
- pts sur contre attaque

## Impact
- perf clutch (%actions positives, offensif et défensif) 
- impact sur l'écart du score on/off
- nb min jouées

## Défense
- nb rebonds
- nb contres
- nb interceptions
- nb fautes provoquées
- BPM défensif

## Création 
- nb assists
- nb turnover
- nb fautes

# Critères pour la détection de profil d'équipe : 
## Rythme et transition
- pace
- durée moyenne possession
- nb de tirs pris tôt
- pts sur contre-attaque

## Attaque
- taux 3pts
- répartition des tirs par zone
- taux de lancers francs
- pts de seconde chance
- taux de paniers assistés
- indice de Gini et de Herfindahl
- taux de rebonds offensifs

## Efficacité globale
- pts marqués/100 possessions
- pts encaissés/100 possessions
- soustraction des deux

## Défense
- répartition par zone des tirs concédés
- eFG adverse
- taux de lancers francs adverses
- taux interceptions
- taux contres
- fautes/possessions
- taux de rebonds défensifs

## Rotation et effectif
- pts du banc
- fréquence des remplacements
- nb joueurs utilisés
- min titulaires/min du banc
- plus minus 5 de départ

## Dynamique du match
- clutch par rapport au score
- séries de pts consécutifs marqués
- séries de pts consécutifs encaissés
- variabilité de l'écart
- nb de reprises du score


# 2e approche (4 facteurs de Dean Oliver) :
- effective Field Goal %
- turnover/possessions
- rebonds offensifs
- taux de lancers francs