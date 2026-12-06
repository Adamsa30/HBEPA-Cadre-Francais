# Architecture et Flux de Données — Cadre HBEPA

**Plan Directeur de Sécurité Cryptographique, d'Audit Télémétrique, d'Intégration Paie et d'Isolation Clinique**  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Diagramme Interactif d'Architecture Système (Mermaid)

```mermaid
flowchart TB
    PARTICIPANT["[ PARTICIPANT ]<br/>Environnement Domicile du Salarié"]

    subgraph EDGE["PASSERELLE DE SÉCURITÉ / PÉRIPHÉRIE ENTREPRISE"]
        direction LR
        VPN["Tunnel VPN Sécurisé<br/>d'Entreprise (AES)"]
        IDP["Fournisseur d'Identité (IdP)"]
        VPN <-->|"2. MFA"| IDP
    end

    subgraph CENTRAL["ARCHITECTURE CENTRALE ET JOURNALISATION"]
        direction TB
        SIEM["Piste d'Audit SIEM Immuable<br/>(Stockage WORM)"]
        MIDDLEWARE["Intergiciel de Pointage Personnalisé HBEPA"]
        MIDDLEWARE -->|"4. Synchroniser la télémétrie<br/>(Les écarts déclenchent une alerte)"| SIEM
    end

    subgraph BUSINESS["UNITÉS OPÉRATIONNELLES CENTRALES DE L'ENTREPRISE"]
        direction LR
        HRIS["Plateforme SIRH Centrale<br/>(Gestion des statuts)"]
        PAYROLL["Service de la Paie<br/>de l'Entreprise"]
    end

    subgraph CLINICAL["FRONTIÈRE CLINIQUE ET DE CONFORMITÉ"]
        direction TB
        BROKER["Courtier de Messagerie Sécurisé<br/>(Charge sortante stricte : CHAÎNE BINAIRE UNIQUEMENT)"]
        OHDB["Base de Données Isolée de Santé au Travail<br/>(Données de santé / Diagnostics fonctionnels au repos)"]
        OHDB -->|"6. Vérifier le statut<br/>('Admissible' / 'Refusé')"| BROKER
    end

    PARTICIPANT -->|"1. Initier la connexion (mTLS 1.3)"| EDGE
    VPN -->|"3. Journaliser la persistance"| CENTRAL
    IDP -->|"3. Journaliser l'authentification"| CENTRAL
    MIDDLEWARE -->|"5. Transmettre les heures de présence<br/>(Code d'aménagement uniquement)"| BUSINESS
    HRIS <-->|"7. Interroger l'admissibilité"| BROKER
```

---

## 2. Schéma de Référence ASCII

```text
                 [ PARTICIPANT ] (Environnement Domicile du Salarié)
                                         │
                                         │ 1. Initier la connexion (mTLS 1.3)
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │    PASSERELLE DE SÉCURITÉ / PÉRIPHÉRIE ENTREPRISE │
               │                                                   │
               │  ┌─────────────────────┐   ┌───────────────────┐  │
               │  │ Tunnel VPN Sécurisé │◄─►│ Fournisseur       │  │
               │  │ d'Entreprise (AES)  │ 2 │ d'Identité (IdP)  │  │
               │  └─────────────────────┘MFA└───────────────────┘  │
               └──────────┬──────────────────────────────┬─────────┘
                          │ 3. Journaliser persistance   │ 3. Journaliser auth.
                          ▼                              ▼
               ┌───────────────────────────────────────────────────┐
               │       ARCHITECTURE CENTRALE ET JOURNALISATION     │
               │                                                   │
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Piste d'Audit SIEM Immuable (Stockage WORM) │  │
               │  └─────────────────────────────────────────────┘  │
               │                         ▲                         │
               │                         │ 4. Synchroniser télémétrie
               │                         │ (Écarts = alerte humaine)
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Intergiciel de Pointage Personnalisé HBEPA  │  │
               │  └─────────────────────────────────────────────┘  │
               └─────────────────────────┬─────────────────────────┘
                                         │
                                         │ 5. Transmettre heures de présence
                                         │ (Code d'aménagement uniquement)
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │   UNITÉS OPÉRATIONNELLES CENTRALES D'ENTREPRISE   │
               │                                                   │
               │  ┌─────────────────────┐   ┌───────────────────┐  │
               │  │ Plateforme SIRH     │   │ Service de la     │  │
               │  │ (Gestion statuts)   │   │ Paie d'Entreprise │  │
               │  └─────────────────────┘   └───────────────────┘  │
               └─────────────────────────┬─────────────────────────┘
                                         ▲
                                         │ 7. Interroger l'admissibilité
                                         ▼
               ┌───────────────────────────────────────────────────┐
               │        FRONTIÈRE CLINIQUE ET DE CONFORMITÉ        │
               │                                                   │
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Courtier de Messagerie Sécurisé             │  │
               │  │ (Sortie stricte : CHAÎNE BINAIRE UNIQUEMENT) │  │
               │  └─────────────────────────────────────────────┘  │
               │                         ▲                         │
               │                         │ 6. Vérifier le statut   │
               │                         │ ('Admissible'/'Refusé') │
               │  ┌─────────────────────────────────────────────┐  │
               │  │ Base Isolée de Santé au Travail             │  │
               │  │ (Données de santé / Diagnostics au repos)   │  │
               │  └─────────────────────────────────────────────┘  │
               └───────────────────────────────────────────────────┘
```

---

## 3. Matrice de Contrôle des Flux de Données

| Étape | Flux | Protocole / Mécanisme de contrôle | Charge utile et frontière de confidentialité |
| :--- | :--- | :--- | :--- |
| **1** | Participant → Périphérie entreprise | TLS mutuel (`mTLS 1.3`) vers VPN d'entreprise chiffré AES | Établit un transport authentifié sans surveillance vidéo ni géolocalisation intrusive |
| **2** | Passerelle VPN ↔ Fournisseur d'identité | Authentification multifacteurs (`MFA`) et jeton OIDC | Lie de manière cryptographique l'identité de session au participant autorisé |
| **3** | Passerelles périphériques → SIEM central | Journalisation serveur automatisée de persistance et d'auth. | Écrit des horodatages inviolables sur stockage immuable (`WORM`) |
| **4** | Intergiciel de pointage → SIEM | Rapprochement télémétrique de session en temps réel | Dirige les écarts pointage/VPN vers une file d'examen humain sans sanction automatique |
| **5** | Pointage → SIRH et Paie | Flux de paie limité à la seule présence | Transmet uniquement les heures vérifiées et le code *Temps d'aménagement approuvé pour la préservation de l'emploi* |
| **6** | Base santé au travail → Courtier | Frontière isolée d'évaluation clinique | Supprime toute donnée médicale ; émet strictement la chaîne binaire `Admissible` ou `Refusé` |
| **7** | SIRH ↔ Courtier de messagerie sécurisé | Interface d'interrogation du statut d'admissibilité | Confirme l'admissibilité active tout en maintenant les dossiers cliniques totalement cloisonnés |
