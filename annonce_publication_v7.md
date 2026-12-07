# Annonce Officielle de Publication : Suite de Référence HBEPA v7.0

**Date de publication :** Décembre 2026 | **Architecte principale :** Anna Rashae Adamina (Avon, Indiana, États-Unis)  
**DOI Zenodo principal (v7.0) :** [`10.5281/zenodo.24776986`](https://zenodo.org/records/24278485) | **Édition française :** [`10.5281/zenodo.24848159`](https://zenodo.org/records/24848159) | **Concept :** `24218017`  
**Dépôts bilingues :** [Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework) (Anglais) • [Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais) (Français)

---

## 1. Présentation de la Version 7.0

Nous avons le plaisir d'annoncer la publication de la **Version 7.0** du cadre politique et de l'architecture technique de référence de l'**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**. Conçue à l'intention des chercheurs sur les droits des personnes handicapées, des cliniques juridiques de droit comparé du travail, des laboratoires d'innovation RH, des ingénieurs en cybersécurité et des rédacteurs législatifs, la version 7.0 fournit une suite complète et vérifiable permettant de dissocier la continuité de l'emploi de la production immédiate durant des périodes de stabilisation de **30, 60 ou 90 jours**.

---

## 2. Nouveautés Principales de la Version 7.0

* **Formulaire Législatif et Note FLSA (`formulaire_proposition_loi_congres.md` et `note_legislative_flsa.md`) :** Traduit le cadre HBEPA en projet de loi modèle (*Loi HBEPA*), codifiant le *Temps d'aménagement approuvé pour la préservation de l'emploi* (`HBEPA-PRES`), une étude ministérielle de 180 jours et un programme pilote volontaire de 12 mois (`suivi_deploiement_pilote.md`).
* **Suite Unifiée des Formulaires Opérationnels (`suite_formulaires_operationnels.md`) :** Normalise l'admission (`Formulaire HBEPA-101`), les bilans à 30/60/90 jours (`Formulaire HBEPA-202`), le règlement des litiges de pointage (`Formulaire HBEPA-303`), la validation clinique minimale (`Formulaire HBEPA-404`), les addendas juridictionnels (`Formulaire HBEPA-505`), les recours internes (`Formulaire HBEPA-606`) et l'équipement sans déplacement (`Formulaire HBEPA-EQP-01`).
* **Architecture Exécutable Python et SQL Zero-Trust (9 modules Python + 2 scripts SQL) :** Comprend des implémentations autonomes sur bibliothèque standard pour la validation multi-portes par lots (`traitement_portes_validation_hbepa.py`), l'orchestration d'audit WORM SHA-256 (`orchestrateur_portes_hbepa.py`), le filtrage binaire clinique `DPI` (`serveur_rappel_clinique_simule.py`), la recertification cron à `J-14` (`cron_nettoyage_base_donnees.py`), le rapprochement hebdomadaire de paie (`rapprochement_hebdomadaire.py`), le traitement non punitif des déconnexions (`traitement_evenements_deconnexion_hbepa.py`) et les scripts SQL PostgreSQL (`schema_base_donnees.sql`, `annulation_base_donnees.sql`).
* **Audit Automatisé GitHub Actions et Parité Bilingue Intégrale :** Vérifié en continu par `.github/workflows/audit.yml` avec une correspondance exacte entre les dépôts anglais et français.

---

## 3. Les Quatre Garde-Fous Fondamentaux Non Négociables

1. **Ségrégation médicale stricte (`VLAN-40`) :** Les attestations cliniques et relevés scolaires d'éducation à la conduite ne franchissent jamais la frontière vers le SIRH ou la Paie — uniquement des balises binaires (`"Admissible"`, `"Informations supplémentaires requises"` ou `"Non admissible"`).
2. **Intégrité absolue des déclarations (`HBEPA-PRES`) :** Les heures de stabilisation fondées sur la présence ne sont jamais déclarées comme rendement productif.
3. **Zéro surveillance environnementale :** La capture webcam continue, l'écoute microphone, le comptage des frappes clavier et la géolocalisation GPS sont strictement interdits.
4. **Garde-fou humain contre le licenciement :** L'échéance d'une période ou une anomalie technique VPN/FAI n'entraîne jamais une rupture automatique du contrat de travail.

---

## 4. Citation Académique

> Adamina, A. R. (2026). *Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Cadre Politique Proposé et Architecture Technique de Référence* (Version 7.0). Zenodo. https://zenodo.org/records/24278485 (Édition française : https://zenodo.org/records/24848159)
