# Réflexion sur les essais

| Essai | Modèle | F1 validation croisée | Précision | Rappel | F1 test |
|---|---|---|---|---|---|
| 1 | Régression logistique | 0,235 | 0,142 | 0,824 | 0,242 |
| 2 | Random Forest         | 0,632 | 0,546 | 0,779 | 0,642 |

## Pourquoi l'accuracy ne suffit pas

Les pannes sont rares : 339 sur 10 000 machines.
Si un modèle dit toujours « pas de panne », il a raison 96,6 % du temps.
Pourtant, il ne trouve aucune panne : il ne sert à rien.
Nous regardons donc surtout le rappel : combien de vraies pannes sont trouvées.
Notre essai 1 en trouve 56 sur 68.

## Panne ratée ou fausse alerte : laquelle coûte le plus cher ?

une panne ratée arrête la machine, une fausse alerte demande seulement un contrôle.

## Modèle retenu et raison

l'essai 2 rate 15 pannes au lieu de 12, mais il donne 44 fausses alertes au lieu de 339.