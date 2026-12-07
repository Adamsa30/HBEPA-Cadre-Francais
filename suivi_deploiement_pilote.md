# Suivi de Déploiement du Programme Pilote Volontaire de 12 Mois — Cadre HBEPA

**Feuille de Route Phasée, Indicateurs Empiriques d'Évaluation et Matrice de Validation (`Loi HBEPA`, Art. 9)**  
**Identifiant du document :** `PILOT-TRK-12M-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de gouvernance et d'éthique de recherche du pilote :** Ce tableau de suivi accompagne les environnements pilotes volontaires en entreprise, les cliniques juridiques universitaires et les études d'évaluation législative (`formulaire_proposition_loi_congres.md`, Art. 9). Toutes les cohortes pilotes fonctionnent sous **Ségrégation Médicale Stricte (`VLAN-40`)**, **Fourniture d'Équipement Sans Frais (`Formulaire HBEPA-EQP-01`)**, **Zéro Surveillance Environnementale** et **Garde-Fou Humain contre le Licenciement**.

---

## 1. Feuille de Route en Cinq Phases du Programme Pilote (12 Mois)

| Phase du pilote | Calendrier | Livrables principaux et artefacts opérationnels | Responsable de validation |
| :--- | :---: | :--- | :--- |
| **Phase 1 : Gouvernance, juridique et RACI** | `Mois 1–2` | Signer le `Formulaire HBEPA-GOV-01` (RACI), choisir l'addenda juridictionnel `Formulaire HBEPA-505` (`Voie A` Indiana ou `Voie B` Multi-juridictions) et valider la revue juridique/éthique. | **Directeur conformité RH** et Conseil juridique |
| **Phase 2 : Déploiement Sandbox Zero-Trust et BDD** | `Mois 2–3` | Configurer la segmentation `VLAN-10 / 20 / 40` (`topologie_reseau.md`), déployer `schema_base_donnees.sql` avec déclencheurs WORM et valider le filtrage `DPI` (`serveur_rappel_clinique_simule.py`). | **Architecte Sécurité IT / IAM** |
| **Phase 3 : Admission et équipement sans déplacement** | `Mois 3–4` | Réaliser l'admission isolée Porte 1 (`Formulaire HBEPA-404` + `formulaire_autorisation_isolation_donnees_hipaa.md`), signer `Formulaire HBEPA-101` et expédier les postes durcis + clés `FIDO2` (`Formulaire HBEPA-EQP-01`). | **Référent Santé au Travail** et Actifs IT |
| **Phase 4 : Blocs actifs de stabilisation (30/60/90 j.)** | `Mois 4–10` | Exécuter le pointage VPN quotidien `NIST SP 800-63 AAL2`, le rapprochement hebdomadaire `HBEPA-PRES` (`rapprochement_hebdomadaire.py`), les contrôles cron `J-14` (`TOM-2026-v1.5`) et les revues `Formulaire HBEPA-202`. | **Service Paie** et Conformité RH |
| **Phase 5 : Audit empirique et bilan législatif** | `Mois 11–12` | Exporter les indicateurs anonymisés de maintien dans l'emploi, d'audit salarial et de confidentialité pour l'**Étude de 180 jours** (`note_legislative_flsa.md`) et exécuter les parcours de transition (`Formulaire HBEPA-202`). | **Architecte principale** et Parrain du pilote |

---

## 2. Indicateurs Empiriques d'Évaluation et KPI de Conformité

| Domaine d'évaluation | Objectif cible | Source de mesure |
| :--- | :---: | :--- |
| **1. Taux de maintien dans l'emploi et couverture santé** | `>= 85 %` de maintien actif des effectifs et avantages sur les blocs de 90 jours | `hbepa_coeur_entreprise.accommodation_profiles` (`Formulaire HBEPA-202`) |
| **2. Intégrité du pare-feu clinique (`VLAN-40`)** | `0` champ médical (PHI) exposé au SIRH, aux managers ou à la Paie | Journaux du Courtier `DPI` et `immutable_audit_log` (`SHA-256`) |
| **3. Exactitude salariale et comptable (FLSA)** | `100 %` des plages de présence codées sous `HBEPA-PRES` (`productive_work_certified = FALSE`) | `rapprochement_hebdomadaire.py` et dossiers `Formulaire HBEPA-303` |
| **4. Respect du garde-fou contre le licenciement** | `0` licenciement automatique déclenché par l'échéance d'un bloc ou une panne VPN/FAI | `Formulaire HBEPA-202` et journaux d'incidents `Formulaire HBEPA-SEC-01` |
| **5. Accessibilité matérielle des participants** | `0 $` de reste à charge matériel/Internet et `0` déplacement physique imposé | Bordereaux de livraison/enlèvement à domicile `Formulaire HBEPA-EQP-01` |

---

## 3. Liste de Contrôle des Jalons du Programme Pilote

- [ ] **Phase 1 achevée :** Matrice RACI (`Formulaire HBEPA-GOV-01`) et addenda juridictionnel (`Formulaire HBEPA-505`) signés.
- [ ] **Phase 2 achevée :** Pipeline CI GitHub Actions (`audit.yml`) et banc de performance local (`banc_performance_hbepa.py`) validés.
- [ ] **Phase 3 achevée :** Tous les participants intégrés via `liste_controle_integration_entreprise.md` avec clés matérielles `FIDO2` testées.
- [ ] **Phase 4 achevée :** Ensemble des bilans à 30, 60 et 90 jours (`Formulaire HBEPA-202`) documentés avec dialogue humain interactif.
- [ ] **Phase 5 achevée :** Synthèse empirique anonymisée compilée pour évaluation académique, RH ou législative (`resume_academique.md`).
