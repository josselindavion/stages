# Prépa entretiens quant

## Ce qui tombe
- Probas / espérances conditionnelles, martingales, marches aléatoires
- Brainteasers et estimations
- Calcul mental rapide (tests en ligne type Optiver / IMC)
- Stats, régression, ML de base
- Code : Python, parfois C++ ; algo classique
- Finance : pricing d'options, Black-Scholes, grecques (surtout en banque)

## Ressources classiques
- Xinfeng Zhou — *A Practical Guide to Quantitative Finance Interviews*
- Mark Joshi — *Quant Job Interview Questions and Answers*
- Timothy Crack — *Heard on the Street*
- Hull — *Options, Futures and Other Derivatives*

## Journal d'entraînement
| Date | Thème | Problèmes faits | Points faibles |
|---|---|---|---|

## Projet faits stylisés / VaR (chiffres réels, vérifiés le 30/12 dans 13_stylized_facts.ipynb)

- S&P 500 et Apple 01/2010–11/2026 (4 251 j), BTC 09/2014–11/2026 (4 456 j), log-rendements journaliers.
- Dépassements de la VaR 99 % (attendu ≈ 42,5) : S&P gaussien 87 (2,05 %), Student 49 (1,15 %) ; Apple 72 / 44 ; BTC 86 / 35 (attendu 44,6).
- À 99,9 % : gaussien S&P dépassé 37 fois au lieu de ~4. Excès de kurtosis S&P ≈ 13.
- LIMITES à assumer en entretien : backtest dans l'échantillon, volatilité constante, pas de test de Kupiec ni de Christoffersen. VaR historique non backtestée (quantile empirique : ~1 % par construction).
