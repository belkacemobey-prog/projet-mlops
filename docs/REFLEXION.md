# Réflexion sur les essais

| Essai | Modèle | F1 validation croisée | Précision | Rappel | F1 test |
|---|---|---|---|---|---|
| 1 | Régression logistique | 0,235 | 0,142 | 0,824 | 0,242 |
| 2 | Random Forest | | | | |

## Pourquoi l'accuracy ne suffit pas

Les pannes sont rares : 339 sur 10 000 machines.
Si un modèle dit toujours « pas de panne », il a raison 96,6 % du temps.
Pourtant, il ne trouve aucune panne : il ne sert à rien.
Nous regardons donc surtout le rappel : combien de vraies pannes sont trouvées.
Notre essai 1 en trouve 56 sur 68.

## Panne ratée ou fausse alerte : laquelle coûte le plus cher ?

À compléter après l'essai 2.

## Modèle retenu et raison

À compléter après l'essai 2.