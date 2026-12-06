# Guide de Déploiement Sandbox et Pilote en Entreprise — Cadre HBEPA

**Manuel Technique d'Exécution des Prototypes de Référence HBEPA et de Configuration des Environnements Pilotes Isolés**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Portée du déploiement et avis de conformité :** Ce guide décrit comment exécuter localement les prototypes Python de référence libres d'accès et comment les laboratoires IT/RH doivent configurer une infrastructure isolée (*sandbox*) pour un programme pilote HBEPA de 12 mois. Il modélise un dispositif volontaire de maintien dans l'emploi et requiert un examen juridique, social et de cybersécurité préalable à toute mise en œuvre opérationnelle.

---

## 1. Exécution Locale des Prototypes de Référence (Zéro Dépendance Externe)

Les deux implémentations Python de référence (`orchestrateur_portes_hbepa.py` et `porte_validation_hbepa.py`) reposent exclusivement sur la **bibliothèque standard Python 3.9+** (`dataclasses`, `datetime`, `enum`, `hashlib`, `json`, `typing`, `uuid`) — sans aucun paquet tiers requis.

### Commandes de Démarrage Rapide
```bash
# 1. Cloner le dépôt français
git clone https://github.com
cd HBEPA-Cadre-Francais

# 2. Exécuter le prototype léger de validation VPN et pointage (Portes 2 et 3)
python3 porte_validation_hbepa.py

# 3. Exécuter l'orchestrateur complet à 4 portes avec vérification d'audit SHA-256
python3 orchestrateur_portes_hbepa.py
```

### Résultat Attendu (`orchestrateur_portes_hbepa.py`)
* **`[Porte 1]`** Émet la décision binaire d'admissibilité (`Admissible`) tout en maintenant les dossiers `DossierClinique` strictement isolés.
* **`[Porte 2]`** Active une période fixe d'aménagement de 90 jours (`Autorisé`) avec dispense des tâches ordinaires de production.
* **`[Porte 3]`** Établit un jeton de session VPN vérifié par MFA et enregistre une plage de `8,0` heures sous *Temps d'aménagement approuvé pour la préservation de l'emploi*.
* **`[Porte 4]`** Génère un lot de paie JSON hermétique aux données médicales (`travail_productif_certifie: false`).
* **`[Audit]`** Confirme `Intégrité de la chaîne vérifiée : True` sur l'ensemble des événements chaînés par hachage cryptographique.

---

## 2. Prérequis d'Infrastructure Sandbox en Entreprise

Lors du déploiement d'un environnement pilote HBEPA (`TOM-2026-v1.5`), les architectes d'infrastructure doivent appliquer une ségrégation logique et réseau stricte entre quatre zones :

| Zone architecturale | Contrôles techniques requis | Configurations interdites |
| :--- | :--- | :--- |
| **Zone 1 : Périphérie et Identité (`Portes 2 et 3`)** | Passerelle VPN d'entreprise (`AES-256-GCM`, `mTLS 1.3`) intégrée au fournisseur d'identité SAML 2.0 / OIDC (`NIST SP 800-63 AAL2` MFA / clés matérielles `FIDO2`) | Capture webcam continue, enregistreurs de frappes clavier ou géolocalisation GPS/Wi-Fi |
| **Zone 2 : Télémétrie Centrale et SIEM** | Journalisation immuable en ajout seul (stockage `WORM`) avec démon automatisé de recertification à `J-14` (*Status Sync Daemon*) | Écrasement silencieux ou suppression des horodatages historiques d'arrivée et de départ |
| **Zone 3 : SIRH Central et Paie** | Code de paie dédié **`HBEPA-PRES`** (*Temps d'aménagement approuvé pour la préservation de l'emploi*) recevant uniquement les heures vérifiées | Toute jointure de base de données ou API exposant les diagnostics cliniques ou le `Formulaire HBEPA-404` |
| **Zone 4 : Coffre-Fort Clinique (`Porte 1`)** | Base isolée de santé au travail (conforme `HIPAA` / `RGPD Art. 5(1)(c)`) reliée par un **Courtier de Chaînes Binaires** (`DPI` : `{"op_verified": 1}` ou `{0}`) | Accès direct en lecture par les supérieurs hiérarchiques, généralistes RH ou prestataires IT externes |

---

## 3. Liste de Contrôle du Déploiement Pilote en Cinq Phases

1. **Validation de la gouvernance et RACI (`Formulaire HBEPA-GOV-01`) :** Désigner les responsables Santé au travail, Sécurité IT, Conformité RH et Paie, et signer le contrôle des pare-feu de données.
2. **Alignement juridictionnel (`Formulaire HBEPA-505`) :** Sélectionner la **Voie A (État de l'Indiana)** ou configurer la **Voie B (Clause multi-juridictions)** pour la périodicité de paie, les heures supplémentaires et les retenues fiscales.
3. **Équipement sans frais à la charge du participant (`Formulaire HBEPA-EQP-01`) :** Expédier les postes préconfigurés et clés matérielles `FIDO2` avec kit de retour prépayé à domicile ; vérifier le durcissement du poste et la désactivation caméra/micro.
4. **Formation des parties prenantes (`Formulaire HBEPA-TRN-01 v2`) :** Réaliser l'intégration quotidienne VPN/MFA en 5 étapes et former l'encadrement aux actions autorisées et interdites.
5. **Préparation du cycle de vie et des recours (`Formulaires HBEPA-202`, `303`, `606`, `SEC-01`) :** Configurer les alertes de réexamen à 30, 60 et 90 jours, le traitement non punitif des anomalies et le garde-fou humain obligatoire contre le licenciement.
