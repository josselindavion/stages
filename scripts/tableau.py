#!/usr/bin/env python3
"""Génère TABLEAU.md à partir de entreprises.csv, offres.csv, contacts.csv et rappels.csv.
Ne jamais modifier TABLEAU.md à la main : relancer `python scripts/tableau.py`."""
import csv
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
def lire(nom):
    with open(ROOT / nom, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))
def d(s):
    try: return date.fromisoformat(s.strip()[:10])
    except Exception: return None

auj = date.today(); h14 = auj + timedelta(days=14)
ent, off, con, rap = lire("entreprises.csv"), lire("offres.csv"), lire("contacts.csv"), lire("rappels.csv")
L = [f"# Tableau de bord des stages ({auj.isoformat()})", "",
     "> Fichier généré par `python scripts/tableau.py`. Ne pas le modifier à la main.", ""]

so = Counter(o["statut"] for o in off)
sc = Counter(c["statut"] for c in con)
envoyees = [o for o in off if o["statut"] in ("envoyé", "test", "entretien", "offre", "refus")]
L += ["## Chiffres", "",
      "| Indicateur | Valeur |", "|---|---|",
      f"| Candidatures envoyées | {len(envoyees)} |",
      f"| … dont cette semaine | {sum(1 for o in envoyees if d(o['date_envoi']) and d(o['date_envoi']) > auj - timedelta(days=7))} |",
      f"| Tests en ligne reçus | {so['test']} |",
      f"| Entretiens | {so['entretien']} |",
      f"| Offres reçues | {so['offre']} |",
      f"| Refus | {so['refus']} |",
      f"| Messages envoyés à des contacts | {sum(v for k, v in sc.items() if k != 'à contacter')} |",
      f"| Réponses de contacts | {sc['réponse'] + sc['appel fait'] + sc['en contact']} |",
      f"| Appels faits | {sc['appel fait']} |", ""]

L += ["## Rappels en retard ou du jour (à faire ou à cocher dans `rappels.csv`)", ""]
retard = [r for r in rap if not r["fait"] and d(r["date"]) and d(r["date"]) <= auj]
L += [f"- **{r['date']}** : {r['texte']}" for r in retard] or ["Rien."]
L += ["", "## Échéances des 14 prochains jours", ""]
ech = [(d(o["date_limite"]), f"{o['entreprise']} : {o['intitule']} (offre {o['id']}, {o['statut']})") for o in off
       if o["statut"] == "repérée" and d(o["date_limite"]) and auj <= d(o["date_limite"]) <= h14]
ech += [(d(e["date_action"]), f"{e['entreprise']} : {e['prochaine_action']} ({e['id']})") for e in ent
        if d(e["date_action"]) and auj <= d(e["date_action"]) <= h14]
ech += [(d(r["date"]), r["texte"]) for r in rap if not r["fait"] and d(r["date"]) and auj < d(r["date"]) <= h14]
L += [f"- **{x.isoformat()}** : {t}" for x, t in sorted(ech)] or ["Rien."]

L += ["", "## Candidatures en cours", "", "| Envoyée le | Entreprise | Poste | Statut |", "|---|---|---|---|"]
for o in sorted(envoyees, key=lambda o: o["date_envoi"], reverse=True):
    if o["statut"] != "refus":
        L.append(f"| {o['date_envoi']} | {o['entreprise']} | {o['intitule']} | {o['statut']} |")

L += ["", "## Offres repérées, à traiter", "", "| Entreprise | Poste | Début | Date limite | Lien |", "|---|---|---|---|---|"]
for o in off:
    if o["statut"] == "repérée":
        L.append(f"| {o['entreprise']} | {o['intitule']} | {o['debut']} | {o['date_limite']} | {o['lien']} |")

L += ["", "## Sites que Josselin vérifie lui-même (priorité haute, les moins récemment vérifiés d'abord)", "",
      "| Entreprise | Dernière vérif. | Lien |", "|---|---|---|"]
for e in sorted([e for e in ent if e["verif"] == "toi" and e["priorite"] == "haute" and e["statut"] != "écarté"],
                key=lambda e: e["derniere_verif"] or "0"):
    L.append(f"| {e['entreprise']} | {e['derniere_verif'] or 'jamais'} | {e['lien_carriere']} |")

(ROOT / "TABLEAU.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print("TABLEAU.md régénéré")
