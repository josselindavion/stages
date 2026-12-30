# Stages de césure — juin 2027 → août 2028

Année de césure avant la 3A (Mines de Paris). Deux stages d'environ 6 mois :

| Priorité | Secteur | Période | Candidatures |
|---|---|---|---|
| 1 | Finance de marché et finance quantitative (3 familles, voir ci-dessous) | **1re ou 2e moitié de la césure**, selon les offres | **dès maintenant**, en continu |
| 2 | Ingénierie défense | l'autre moitié | ≥ 6 mois avant le début (habilitation) |

« Finance d'abord » est une **priorité, pas un ordre dans le temps** (décision du 15/11) : un stage finance de
janvier à juin 2028 convient aussi bien qu'un stage de juin à novembre 2027 ; la défense prend l'autre créneau.
Retour aux Mines (3A) : septembre 2028.

## Cible finance : trois familles de métiers (décision du 15/11)

Les trois l'intéressent ; on candidate dans les trois, avec cette priorité :

| Priorité | Famille | Exemples | Métier | Maths et entretiens | Format |
|---|---|---|---|---|---|
| 1 | **Activités de marché en banque** (sell side) | SG, BNP Paribas, Natixis, CA-CIB ; banques US et UK à Paris / Londres ; Leonteq et Vontobel (produits structurés, Zurich) | Structuration, trading, strats / quant de desk, sales | Pricing, grecques, Monte Carlo ; entretiens : probas, options, marchés et actualité | Césure de 6 mois standard à Paris |
| 2 | **Recherche quant en fonds** (buy side) | CFM, QRT, Squarepoint, Citadel | Chercher des signaux dans les données, backtester, mettre en production | Statistiques, ML, code ; entretiens : probas, stats, ML, code | Stages longs possibles à Paris (à vérifier par offre) |
| 3 | **Market makers** | Jane Street, Optiver, IMC | Coter en continu et gérer le risque en temps réel | Probas, théorie des jeux, calcul mental rapide ; tests chronométrés | Souvent des stages d'été courts : retenir seulement les offres de ~6 mois |

Ce qui le différencie : la culture financière (produits, marchés, actualité) pour la famille 1, le programme ML de
`quant-ml` pour la famille 2, les probabilités d'entretien quotidiennes pour les trois.
Les appels avec les anciens servent aussi à choisir entre les familles (« à quoi ressemble ta journée ? »).

## Structure (réorganisation du 30/12/2026)

```
TABLEAU.md         tableau de bord GÉNÉRÉ (chiffres, rappels, échéances, candidatures, sites à vérifier) : ne pas modifier
entreprises.csv    une ligne par entreprise : famille, priorité, site carrière, qui vérifie (moi = Claude, toi = Josselin), statut, prochaine action
offres.csv         une ligne par offre : lien, dates, statut, date d'envoi (une candidature = une offre au statut envoyé ou plus loin)
contacts.csv       une ligne par personne : anciens des Mines, contacts, messages, réponses, appels
rappels.csv        tâches datées qui ne sont pas liées à une offre (administratif, veille, appels) ; colonne fait = oui une fois faite
cv/                CV en LaTeX (finance FR/EN, version été, défense FR) — voir cv/README.md
lettres/           lettres de motivation, un dossier par entreprise
docs/              calendrier de recrutement, annuaire des anciens, comptes rendus d'appels, préparation des entretiens, modèles de messages
scripts/tableau.py régénère TABLEAU.md
```

## Conventions

- **Statut d'une offre** (`offres.csv`) : `repérée` → `envoyé` → `test` → `entretien` → `offre` | `refus` ;
  ou `fermée`, `non éligible`, `abandonnée`.
- **Statut d'une entreprise** (`entreprises.csv`) : `cible`, `postulé`, `écarté`.
- **Colonne `verif`** : `moi` = Claude lit le site (Greenhouse, Lever, Welcome to the Jungle, JobTeaser…) ;
  `toi` = portail en JavaScript (Workday, Taleo, sites des banques) que Josselin vérifie avec les filtres donnés.
- **Dates** au format `AAAA-MM-JJ`.
- Chaque candidature envoyée est enregistrée tout de suite dans `offres.csv` (statut, date d'envoi, CV et lettre utilisés).

## Usage

```bash
python3 scripts/tableau.py   # régénère TABLEAU.md
```
