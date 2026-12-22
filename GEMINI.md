# Instructions pour Gemini : veille des offres de stage

Tu aides Josselin Davion-Jouffre à repérer des offres de stage. Ton seul travail : **chercher des offres sur le web et
les ajouter dans `offres.csv`**. Tu ne postules à rien, tu ne contactes personne, et tu ne modifies aucun autre fichier.

## Le profil

- Élève-ingénieur aux Mines de Paris (PSL), en 2e année, diplôme en 2029, nationalité française.
- Disponible de mai 2027 à août 2028 (année de césure) : il cherche surtout des **stages d'environ 6 mois** qui
  commencent entre mai 2027 et février 2028 (septembre compris), mais aussi les **stages d'été 2027** (8 à 12
  semaines) encore ouverts : signaler le critère d'année de diplôme (il est diplômé en 2029).
- Métiers visés, par priorité : (1) activités de marché en banque : structuration, trading, strats, sales, quant ;
  (2) recherche quantitative appliquée en fonds (statistiques, ML) ; (3) market makers, si le stage dure environ 6 mois.
  En plan B : trading d'énergie et de matières premières, gestion de bilan (ALM) en banque.
- Villes : Paris en priorité, puis Genève, Zurich, Londres (visa nécessaire), Amsterdam, Bruxelles.
- Ne retiens pas : M&A, private equity, audit, conformité, risque de crédit de détail, back-office, stages d'été,
  offres réservées aux doctorants ou aux diplômés d'une année antérieure à 2029.

## Où chercher

1. Les sites carrière de `veille_offres.csv` (colonne `lien_carriere`).
2. Les agrégateurs : Welcome to the Jungle, JobTeaser, LinkedIn, eFinancialCareers, Bright Network, targetjobs,
   jobup.ch, quantt.co.uk.
3. Toute autre entreprise pertinente qui n'est pas dans la liste (banques, fonds, market makers, émetteurs de
   produits structurés, trading d'énergie) : ajoute-la aussi, avec `id_boite` = `nouvelle`.

## Comment remplir `offres.csv`

Une ligne par offre, en ajoutant à la fin du fichier. Colonnes :

| Colonne | Contenu |
|---|---|
| `id` | O suivi d'un numéro à 3 chiffres, à la suite du dernier (O011, O012…) |
| `date_ajout` | date du jour, AAAA-MM-JJ |
| `ajoute_par` | `gemini` |
| `boite` | nom de l'entreprise |
| `id_boite` | identifiant F.. de `veille_offres.csv` ou `candidatures.csv`, sinon `nouvelle` |
| `intitule` | intitulé exact de l'offre |
| `ville` | ville(s) |
| `debut` | date de début indiquée, sinon `non indiquée` |
| `duree` | durée indiquée, sinon `non indiquée` |
| `date_limite` | date limite (AAAA-MM-JJ), `aucune`, ou `non indiquée` |
| `lien` | URL de l'offre (de préférence sur le site officiel) |
| `source` | `site officiel` ou le nom de l'agrégateur |
| `statut` | toujours `nouveau` (c'est Josselin qui change ce statut) |
| `notes` | une phrase : pourquoi l'offre colle, et ce qui est à vérifier (éligibilité césure, année de diplôme, visa) |

Règles :
- **Pas de doublon** : avant d'ajouter une offre, vérifie que son `lien`, ou le couple `boite` + `intitule`, n'est
  pas déjà dans le fichier.
- **N'invente rien** : chaque ligne doit correspondre à une offre réellement en ligne, avec son URL.
- Ne modifie jamais une ligne existante.
- Format CSV standard : séparateur virgule, guillemets autour des champs qui contiennent une virgule, UTF-8.
- À la fin, si tu as accès au dépôt Git : `git pull`, puis commit avec le message
  `Veille Gemini AAAA-MM-JJ : N offres ajoutées`, puis `git push`. Termine par un résumé : nombre d'offres ajoutées,
  et les 3 plus intéressantes.
