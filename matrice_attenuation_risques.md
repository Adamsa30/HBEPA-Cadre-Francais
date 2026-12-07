# Registre des Risques d'Entreprise et Matrice d'Atténuation — Cadre HBEPA

**Contrôles Juridiques, Confidentialité Médicale, Cybersécurité, Temps de Travail et Dignité Humaine**  
**Identifiant du document :** `RISK-MTX-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de gouvernance des risques :** Le cadre HBEPA est conçu pour éliminer les quatre risques majeurs des dispositifs d'aménagement à distance : **(1) la fuite non autorisée de données cliniques (PHI)**, **(2) la fausse certification de travail productif (FLSA)**, **(3) la surveillance intrusive des salariés** et **(4) le licenciement automatique punitif en cas d'incident technique ou médical**.

---

## 1. Matrice Transversale des Risques et Mesures d'Atténuation

| ID et domaine du risque | Scénario de risque et impact potentiel | Niveau résiduel | Contrôles préventifs et détectifs | Artefact de vérification |
| :--- | :--- | :---: | :--- | :--- |
| **`RSK-01` Confidentialité clinique (`VLAN-40`)** | Exposition non autorisée de diagnostics médicaux, traitements ou relevés scolaires d'éducation à la conduite aux RH, managers ou à la Paie (violation `RGPD` / `HIPAA`). | **Faible** | Coffre clinique cloisonné `VLAN-40` (`AES-256` + clés HSM) ; trafic sortant limité à un Courtier Binaire `DPI` filtré par schéma (`{"op_verified": 1}` ou `{0}`). | `serveur_rappel_clinique_simule.py` et `manuel_operations_sante_travail.md` |
| **`RSK-02` Temps de travail et paie (`FLSA`)** | Déclaration d'une présence non productive de stabilisation comme rendement productif, ou omission du contrôle des heures supplémentaires (`29 U.S.C. §§ 206–207`). | **Faible** | Codification transparente sous **`HBEPA-PRES`** avec `productive_work_certified = FALSE`, taux écrits (`Formulaires HBEPA-101` / `505`) et alertes automatiques `> 40,0 h/semaine`. | `rapprochement_hebdomadaire.py` et `note_legislative_flsa.md` |
| **`RSK-03` Rupture automatique punitive** | Échéance d'un bloc (`30/60/90` jours) ou délai de rendez-vous médical entraînant une rupture automatique du contrat ou la perte de la couverture santé. | **Faible** | Démon automatisé de recertification à `J-14` (`TOM-2026-v1.5`), **période de grâce administrative de 14 jours** et **Garde-Fou Humain contre le Licenciement** (`Formulaire HBEPA-202`). | `cron_nettoyage_base_donnees.py` et `demon_recertification_porte4.md` |
| **`RSK-04` Pannes techniques et déconnexions** | Coupure Internet/électricité à domicile, bascule VPN ou panne de clé `FIDO2` qualifiée à tort de fraude ou entraînant une retenue de salaire. | **Faible** | Pointage hors bande, **Maintien Administratif (`HBEPA-PRES` préservé)**, traitement non punitif des déconnexions et remplacement matériel à domicile sans déplacement (`Formulaire HBEPA-EQP-01`). | `traitement_evenements_deconnexion_hbepa.py` et `EMERGENCY_RECOVERY.md` |
| **`RSK-05` Surveillance intrusive du salarié** | Dérive vers la capture webcam continue, le comptage des frappes clavier ou le suivi GPS portant atteinte à la dignité et à la vie privée. | **Faible** | Verrouillage matériel MDM caméra/micro/GPS, exclusion dans l'interface RBAC (`specification_tableau_bord_gestion.md`) et authentification serveur `NIST SP 800-63 AAL2` uniquement. | `SECURITY_HARDENING.md` et `faq_securite_informatique.md` |
| **`RSK-06` Altération des journaux d'audit** | Modification interne par un administrateur des horodatages historiques de présence ou des transitions de portes. | **Faible** | Chaînage cryptographique `SHA-256` en ajout seul (`orchestrateur_portes_hbepa.py`), stockage immuable `WORM` et déclencheurs SQL `BEFORE UPDATE OR DELETE`. | `schema_base_donnees.sql` et `annulation_base_donnees.sql` |

---

## 2. Assurance Continue et Voies de Recours

1. **Vérification CI automatisée (`.github/workflows/audit.yml`) :** Chaque mise à jour du dépôt exécute l'ensemble des prototypes Python et contrôle l'absence de données personnelles.
2. **Recours interne sous 15 jours ouvrés (`Formulaire HBEPA-606`) :** Tout participant contestant une décision de Porte 1, un non-renouvellement de Porte 2 ou une alerte d'audit de Porte 3 bénéficie d'un examen indépendant sans rétorsion.
