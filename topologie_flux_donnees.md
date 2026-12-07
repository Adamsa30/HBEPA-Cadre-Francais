# Topologie des Flux de Données et de Segmentation Réseau — Cadre HBEPA

**Isolation VLAN, Matrice des Ports Pare-Feu, Frontières Cryptographiques et Résidence des Données**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de sécurité topologique :** Le cadre HBEPA impose une **micro-segmentation Zero-Trust** stricte entre quatre zones réseau isolées. Les dossiers cliniques bruts (`Formulaire HBEPA-404`) et les relevés scolaires d'éducation à la conduite sont confinés dans un VLAN clinique non routable (`VLAN-40`), relié aux zones SIRH/Paie uniquement via un **Courtier de Chaînes Binaires filtré par inspection approfondie des paquets (`DPI`)**.

---

## 1. Diagramme de Topologie Segmentée de Bout en Bout

```mermaid
flowchart LR
    subgraph Z0["ZONE 0 : PÉRIPHÉRIE RÉSIDENTIELLE"]
        WS["Poste Géré<br/>Clé FIDO2 / WebAuthn<br/>(Caméra/Micro/GPS Désactivés)"]
    end

    subgraph Z1["ZONE 1 : DMZ / PASSERELLE D'IDENTITÉ (VLAN-10)"]
        VPN["Passerelle VPN NGFW<br/>IPsec IKEv2 / mTLS 1.3"]
        IDP["Fournisseur d'Identité (IdP)<br/>SAML 2.0 / OIDC + MFA AAL2"]
        VPN <-->|"UDP 1812 / TCP 443"| IDP
    end

    subgraph Z2["ZONE 2 : TÉLÉMÉTRIE ET CŒUR SIRH (VLAN-20)"]
        MW["Intergiciel de Pointage<br/>(Moteur HBEPA-PRES)"]
        SIEM["SIEM Immuable / WORM<br/>(Chaîne d'Audit SHA-256)"]
        HRIS["SIRH Central et Paie<br/>(Hermétique au Médical)"]
        MW -->|"TCP 6514 (Syslog TLS)"| SIEM
        MW -->|"TCP 443 (mTLS)"| HRIS
    end

    subgraph Z3["ZONE 3 : COFFRE CLINIQUE (VLAN-40 — CLOISONNÉ)"]
        BROKER["Courtier Binaire DPI<br/>(Autorise UNIQUEMENT op_verified 1/0)"]
        OHDB["Base Santé au Travail<br/>(AES-256 + Clés HSM)"]
        OHDB -->|"mTLS 1.3 Interne"| BROKER
    end

    WS ==>|"UDP 500/4500 ou TCP 443<br/>(AES-256-GCM)"| VPN
    VPN -->|"TCP 443 (mTLS)"| MW
    HRIS <-->|"TCP 443 (Binaire Seul)"| BROKER
```

---

## 2. Matrice des Listes de Contrôle d'Accès (ACL) et Ports Pare-Feu

| Zone source | Zone destination | Protocole et port | Chiffrement et auth. | Charge utile autorisée / Règle de blocage |
| :--- | :--- | :---: | :--- | :--- |
| **Zone 0 (Poste domicile)** | **Zone 1 (Passerelle VPN)** | `UDP 500/4500` ou `TCP 443` | `IPsec IKEv2` / `mTLS 1.3` (`AES-256-GCM`) | Négociation de tunnel chiffré uniquement ; *split-tunneling* et télémétrie caméra/GPS bloqués. |
| **Zone 1 (Passerelle VPN)** | **Zone 1 (IdP / MFA)** | `TCP 443` / `UDP 1812` | `OIDC / SAML 2.0` (`RS256` / `ES256`) | Vérification matérielle `FIDO2` / `AAL2` ; rejet de toute requête non authentifiée. |
| **Zone 1 (Passerelles)** | **Zone 2 (Intergiciel & SIEM)** | `TCP 443` & `TCP 6514` | `mTLS 1.3` + `TLS 1.3` | Événements d'ouverture/maintien/fermeture de session et journaux chaînés SHA-256. |
| **Zone 2 (Pointage)** | **Zone 2 (SIRH & Paie)** | `TCP 443` | `mTLS 1.3` + JWT `RBAC` | Heures approuvées `HBEPA-PRES` et `travail_productif_certifie: false` ; zéro champ clinique. |
| **Zone 3 (Coffre clinique)** | **Zone 2 (SIRH Central)** | `TCP 443` (via Courtier) | `mTLS 1.3` + Filtre schéma `DPI` | **Autorise UNIQUEMENT :** `{"op_verified": 1}` ou `{0}` + décision binaire. **Rejette toute donnée médicale.** |
| **Zone 2 (SIRH / Managers)** | **Zone 3 (Coffre clinique)** | **TOUT BLOQUER** | Isolation matérielle VLAN | Toute requête directe, connexion SQL ou lecture de fichier vers le `VLAN-40` est bloquée. |

---

## 3. Cycle de Vie de Résidence, Chiffrement et Conservation des Données

| Classification des données | Zone de stockage | Chiffrement et garde des clés | Politique de conservation et destruction |
| :--- | :--- | :--- | :--- |
| **Attestations cliniques et relevés (`Formulaire HBEPA-404`)** | Coffre clinique `VLAN-40` | `AES-256` au repos ; clés HSM détenues uniquement par les Référents Santé au Travail | Conservation conforme au RGPD / lois médicales ; effacement cryptographique à l'échéance. |
| **Journaux d'audit VPN, IdP et pointage (`Porte 3`)** | SIEM WORM `VLAN-20` | `AES-256` + chaînage `SHA-256` (`JournalAuditImmuable`) | Conservation immuable verrouillée selon les obligations légales d'audit du temps de travail. |
| **Lots de paie et déclarations (`HBEPA-PRES`)** | Base Paie `VLAN-20` | `AES-256` + contrôle strict `RBAC` | Calendrier légal de conservation comptable et sociale (hermétique aux données médicales). |
| **Jetons éphémères du courtier (`Cron J-14`)** | Mémoire `VLAN-10 / 40` | Clés de session éphémères `mTLS 1.3` | Aucun stockage persistant sur disque ; purge immédiate dès l'achèvement de l'échange binaire `DPI`. |
