# Spécification du Démon Automatisé de Recertification Porte 4 (`Status Sync Daemon`)

**Service Cron Sans Intervention à `J-14`, Architecture de Jetons Éphémères `mTLS 1.3` et Automate d'États Non-Licenciement**  
**Identifiant du document :** `TOM-G4-DAEMON-v1.0` | **Implémentation de référence :** `cron_nettoyage_base_donnees.py`  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de confidentialité et de continuité du démon :** Le **Status Sync Daemon** de la Porte 4 automatise le renouvellement des blocs d'aménagement de 30, 60 et 90 jours sans intervention d'un supérieur hiérarchique ni exposition clinique. Il fonctionne exclusivement sur des clés pseudonymisées via `mTLS 1.3`, purge immédiatement de la mémoire les jetons éphémères du courtier après chaque échange binaire filtré (`DPI`), et applique une **période de grâce administrative de 14 jours** ainsi que le **Garde-Fou contre le Licenciement**.

---

## 1. Pipeline d'Exécution du Démon et Transitions d'États

```mermaid
stateDiagram-v2
    [*] --> Autorisé: Activation Porte 2 (30/60/90j)
    Autorisé --> Requete_J14_Envoyee: Cron détecte l'échéance J-14
    Requete_J14_Envoyee --> Autorisé: Courtier DPI renvoie {"op_verified": 1} (Bloc prolongé)
    Requete_J14_Envoyee --> Periode_Grace_14j: Échéance atteinte sans renouvellement (0 / En attente)
    Periode_Grace_14j --> Autorisé: Formulaire HBEPA-404 télésanté validé sous 14j
    Periode_Grace_14j --> En_Attente_Examen_Interactif: Grâce de 14j écoulée (Garde-Fou Non-Licenciement)
    En_Attente_Examen_Interactif --> [*]: Réexamen Humain RH (Formulaire HBEPA-202)
```

---

## 2. Tâches Cron Planifiées et Paramètres Opérationnels

| Tâche Cron | Fréquence | Zone et table cibles | Logique d'exécution et garde-fou |
| :--- | :---: | :--- | :--- |
| **`hbepa-scan-echeance-j14`** | Quotidien `02:00 UTC` | `VLAN-20` `accommodation_profiles` | Analyse `review_date_utc` ; lorsque `jours_restants <= 14`, transmet un jeton `mTLS 1.3` anonymisé au Courtier de Messagerie Sécurisé (`/v1/broker/eligibility/{employee_id}`). |
| **`hbepa-purge-jetons-ephemeres`** | Toutes les `5 minutes` | Mémoire volatile `VLAN-10 / 40` | Purge les jetons du courtier terminés ou expirés (`> 300 s`) (`purger_jetons_ephemeres`) ; garantit zéro stockage persistant sur disque des clés de session. |
| **`hbepa-garde-periode-grace`** | Horaire | `VLAN-20` `accommodation_profiles` | Bascule les blocs arrivés à échéance en `'Periode_Grace_14j'` (maintien de la persistance VPN et de la paie `HBEPA-PRES`) et oriente les périodes de grâce écoulées vers `'En_Attente_Examen_Interactif'` (**blocage de toute rupture automatique**). |
| **`hbepa-purge-conservation-coffre`** | Quotidien `03:30 UTC` | `VLAN-40` `clinical_submissions` | Exécute la destruction des clés HSM (`EFFACE_CRYPTOGRAPHIQUEMENT_CLE_HSM_DETRUITE`) sur les dossiers cliniques expirés (`purger_dossiers_cliniques_expires`) tout en préservant les journaux WORM du `VLAN-20`. |

---

## 3. Contrôles de Sécurité et d'Observabilité du Démon

* **Compte de service à moindre privilège :** S'exécute sous une identité RBAC non interactive (`svc-hbepa-sync`) autorisée à interroger `accommodation_profiles` et le Courtier Binaire `DPI`, avec **zéro accès en lecture** à `hbepa_coffre_clinique.clinical_submissions`.
* **Scellement cryptographique d'audit :** Chaque transition d'état, purge de jeton et activation de période de grâce ajoute un événement chaîné `SHA-256` dans `hbepa_coeur_entreprise.immutable_audit_log`.
* **Intégration tolérante aux pannes :** Les délais réseau transitoires entre le démon et le courtier déclenchent `GestionnaireRepriseBaseHBEPA` (`gestionnaire_nouvelle_tentative_base.py`) avec temporisation exponentielle avant toute alerte non punitive `Formulaire HBEPA-SEC-01`.
