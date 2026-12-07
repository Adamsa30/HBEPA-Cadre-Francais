# Dictionnaire de Données et Schéma de Base de Données d'Entreprise — Cadre HBEPA

**Tables Relationnelles Normalisées, Types de Colonnes, Zones d'Isolation VLAN et Frontières de Confidentialité**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat d'isolation des schémas :** Les tables de la **Zone 3 (Coffre clinique cloisonné `VLAN-40`)** et de la **Zone 2 (`VLAN-20` SIRH central et Paie)** sont physiquement et logiquement séparées. Toute clé étrangère inter-zones est strictement interdite ; la liaison repose exclusivement sur des identifiants pseudonymisés `employee_id` acheminés via le **Courtier de Chaînes Binaires DPI** (`{"op_verified": 1}` ou `{0}`).

---

## 1. Zone 3 (`VLAN-40` Coffre Clinique Cloisonné) : `clinical_submissions`

*Correspond à `DossierClinique` (`orchestrateur_portes_hbepa.py`) et au `Formulaire HBEPA-404`. Chiffré au repos (`AES-256` + clés HSM) sans aucun droit de lecture pour les RH ou la Paie.*

| Nom de colonne | Type de données | Contraintes | Description et classification de confidentialité |
| :--- | :--- | :--- | :--- |
| `vault_id` | `UUID` | `PRIMARY KEY` | Identifiant interne unique du dossier clinique (`Formulaire HBEPA-404`). |
| `employee_id` | `VARCHAR(32)` | `NOT NULL, INDEXED` | Clé pseudonyme du participant (aucun NIR ni diagnostic dans la chaîne). |
| `has_qualifying_condition` | `BOOLEAN` | `NOT NULL` | Attestation clinique confirmant une affection physique, psychique ou neurologique admissible. |
| `functional_limitations_summary` | `TEXT` | `CHIFFRÉ (HSM)` | Notes minimales de restriction de travail/trajet (jamais de dossier médical complet). |
| `driver_education_completed` | `BOOLEAN` | `NOT NULL` | Vérification du relevé scolaire (`FALSE` confirme l'absence historique de formation à la conduite). |
| `expected_duration_days` | `INTEGER` | `CHECK IN (30,60,90)` | Intervalle de stabilisation recommandé par le clinicien. |
| `binary_determination` | `VARCHAR(32)` | `NOT NULL` | Décision sortante restreinte : `'Admissible'`, `'Informations supplémentaires requises'` ou `'Non admissible'`. |
| `retention_expires_utc` | `TIMESTAMPTZ` | `NOT NULL` | Échéance légale déclenchant l'effacement cryptographique HSM (`cron_nettoyage_base_donnees.py`). |

---

## 2. Zone 2 (`VLAN-20` SIRH Central) : `accommodation_profiles`

*Correspond à `ProfilAmenagement` (`orchestrateur_portes_hbepa.py`) et aux `Formulaires HBEPA-101` / `HBEPA-202`. Table opérationnelle hermétique aux données médicales.*

| Nom de colonne | Type de données | Contraintes | Description et règle opérationnelle |
| :--- | :--- | :--- | :--- |
| `profile_id` | `UUID` | `PRIMARY KEY` | Identifiant unique de l'accord d'aménagement HBEPA (`Formulaire HBEPA-101`). |
| `employee_id` | `VARCHAR(32)` | `UNIQUE, NOT NULL` | Relie le participant au SIRH central sans exposer aucune donnée clinique. |
| `op_verified` | `SMALLINT` | `CHECK IN (0, 1)` | Balise binaire plate reçue du courtier DPI Porte 1 (`1` = Admissible, `0` = Non vérifié/En pause). |
| `accommodation_status` | `VARCHAR(40)` | `NOT NULL` | État du cycle : `'Autorisé'`, `'Periode_Grace_14j'`, `'En_Pause_Anomalie'` ou `'En_Attente_Examen_Interactif'`. |
| `approved_start_time` | `TIME` | `NOT NULL` | Heure quotidienne écrite de début de poste (ex. `09:00:00`). |
| `approved_end_time` | `TIME` | `NOT NULL` | Heure quotidienne écrite de fin de poste (ex. `17:00:00`). |
| `time_zone` | `VARCHAR(64)` | `NOT NULL` | Identifiant de fuseau horaire IANA (ex. `'America/Indiana/Indianapolis'`). |
| `evaluation_interval_days` | `INTEGER` | `CHECK IN (30,60,90)` | Intervalle fixe de point de contrôle (`Formulaire HBEPA-202`). |
| `review_date_utc` | `TIMESTAMPTZ` | `NOT NULL` | Échéance déclenchant la boucle automatisée de recertification à `J-14` (`TOM-2026-v1.5`). |
| `production_duties_exempt` | `BOOLEAN` | `DEFAULT TRUE` | Applique la dispense formelle des quotas habituels de production. |

---

## 3. Zone 2 (`VLAN-20` Intergiciel de Pointage) : `timekeeping_entries`

*Correspond à `RelevePointage` (`orchestrateur_portes_hbepa.py`) et au `Formulaire HBEPA-303`. Interdit toute colonne GPS, webcam ou frappe clavier.*

| Nom de colonne | Type de données | Contraintes | Description et règle d'intégrité FLSA |
| :--- | :--- | :--- | :--- |
| `entry_id` | `UUID` | `PRIMARY KEY` | Identifiant immuable de l'enregistrement de poste. |
| `employee_id` | `VARCHAR(32)` | `NOT NULL, INDEXED` | Identifiant du participant. |
| `vpn_session_id` | `VARCHAR(64)` | `NOT NULL` | Identifiant cryptographique du tunnel VPN d'entreprise (`AES-256-GCM`). |
| `mfa_assurance_level` | `VARCHAR(32)` | `NOT NULL` | Niveau d'authentification matérielle (`'NIST-800-63-AAL2'` ou `'AAL3'`). |
| `clock_in_utc` | `TIMESTAMPTZ` | `NOT NULL` | Horodatage authentifié d'arrivée. |
| `clock_out_utc` | `TIMESTAMPTZ` | `NULLABLE` | Horodatage authentifié de départ. |
| `labor_classification_code` | `VARCHAR(32)` | `DEFAULT 'HBEPA-PRES'` | Code de paie transparent (*Temps d'aménagement approuvé pour la préservation de l'emploi*). |
| `hours_logged` | `NUMERIC(5,2)` | `CHECK >= 0` | Heures de présence vérifiées transmises au service de la paie. |
| `flagged_for_review` | `BOOLEAN` | `DEFAULT FALSE` | Dirige les écarts techniques de session vers un examen humain (`Formulaire HBEPA-SEC-01`) ; jamais de rupture auto. |

---

## 4. Zone 2 (`VLAN-20` Stockage SIEM WORM) : `immutable_audit_log`

*Correspond à `EvenementAudit` (`orchestrateur_portes_hbepa.py`). Conservé sur stockage immuable en écriture unique (`WORM`).*

| Nom de colonne | Type de données | Contraintes | Description et règle d'inviolabilité |
| :--- | :--- | :--- | :--- |
| `event_id` | `UUID` | `PRIMARY KEY` | Identifiant unique d'événement d'audit en ajout seul. |
| `timestamp_utc` | `TIMESTAMPTZ` | `NOT NULL` | Horodatage UTC synchronisé côté serveur. |
| `gate` | `VARCHAR(48)` | `NOT NULL` | Porte de gouvernance émettrice (`Porte 1` à `Porte 4`). |
| `actor_role` | `VARCHAR(64)` | `NOT NULL` | Rôle RBAC exécutant l'action (ex. `'Référent santé au travail'`, `'Directeur conformité RH'`). |
| `action` | `VARCHAR(64)` | `NOT NULL` | Verbe d'audit normalisé (ex. `'DECISION_BINAIRE_EMISE'`, `'POINTAGE_ARRIVEE_ENREGISTRE'`). |
| `previous_hash` | `CHAR(64)` | `NOT NULL` | Empreinte `SHA-256` de l'enregistrement précédent (`0`×64 pour l'événement initial). |
| `event_hash` | `CHAR(64)` | `UNIQUE, NOT NULL` | Empreinte cryptographique `SHA-256` scellant la charge actuelle et `previous_hash`. |
