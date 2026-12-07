# Architecture Réseau d'Entreprise et Topologie Physique/Logique — Cadre HBEPA

**Concentrateurs VPN Haute Disponibilité, Isolation VLAN Couche 3 (`VLAN-10`, `VLAN-20`, `VLAN-40`) et Cloisonnement Matériel**  
**Identifiant du document :** `NET-TOPO-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat d'isolation réseau et de haute disponibilité :** Le cadre HBEPA sépare les postes résidentiels, les passerelles d'identité, les serveurs centraux SIRH/Paie et le coffre-fort clinique de Santé au Travail sur des sous-réseaux de couche 3 distincts (`VLAN-10`, `VLAN-20`, `VLAN-40`). Des concentrateurs VPN redondants garantissent une reprise en `< 2 heures` (`EMERGENCY_RECOVERY.md`), tandis que les règles matérielles de pare-feu imposent un cloisonnement strict autour du coffre clinique.

---

## 1. Diagramme d'Infrastructure Réseau Haute Disponibilité

```mermaid
flowchart TB
    subgraph EDGE["PÉRIPHÉRIE RÉSIDENTIELLE ET WAN"]
        HOME["Poste Domicile Géré<br/>(Plage VPN 10.240.0.0/16)<br/>Clé FIDO2 • Caméra/Micro/GPS Verrouillés"]
        ISP["Transit WAN Chiffré<br/>(IPsec IKEv2 / mTLS 1.3)"]
        HOME ==> ISP
    end

    subgraph DMZ["VLAN-10 : DMZ IDENTITÉ ET VPN (10.10.10.0/24)"]
        VPN1["Concentrateur VPN Principal<br/>(10.10.10.10 — Actif)"]
        VPN2["Concentrateur VPN Secondaire<br/>(10.10.10.11 — Secours)"]
        IDP["Cluster IdP SAML 2.0 / OIDC<br/>(10.10.10.20 — NIST AAL2/AAL3)"]
        ISP --> VPN1
        ISP -.->|"Bascule (< 2h RTO)"| VPN2
        VPN1 <--> IDP
        VPN2 <--> IDP
    end

    subgraph CORE["VLAN-20 : CŒUR ENTREPRISE ET SIEM WORM (10.10.20.0/24)"]
        FW["Pare-Feu Interne NGFW<br/>(Contrôle L7 + Filtrage DPI)"]
        APP["Cluster Pointage et SIRH<br/>(10.10.20.30 — HBEPA-PRES)"]
        SIEM["Coffre SIEM Immuable WORM<br/>(10.10.20.40 — Chaîne SHA-256)"]
        VPN1 --> FW
        VPN2 --> FW
        FW --> APP
        APP --> SIEM
    end

    subgraph VAULT["VLAN-40 : COFFRE CLINIQUE CLOISONNÉ (10.10.40.0/24)"]
        BROKER["Courtier Binaire DPI<br/>(10.10.40.10 — Port 443 Seul)"]
        HSM["Base Clinique + Module HSM<br/>(10.10.40.50 — AES-256)"]
        FW <-->|"Schéma Binaire Strict Uniquement<br/>({"op_verified": 1/0})"| BROKER
        BROKER <--> HSM
    end
```

---

## 2. Attribution des Sous-Réseaux et Contrôles de Routage

| Sous-réseau / VLAN | Bloc CIDR | Services hébergés | Politique de routage et de bascule |
| :--- | :---: | :--- | :--- |
| **Plage VPN résidentielle** | `10.240.0.0/16` | Postes fournis aux participants (`Formulaire HBEPA-EQP-01`) | Routage tunnel complet obligatoire ; *split-tunneling* désactivé ; isolation client-à-client (`client-isolation`). |
| **`VLAN-10` (DMZ Identité)** | `10.10.10.0/24` | Passerelles VPN actif/secours et IdP `NIST SP 800-63` | Bascule VRRP entre concentrateur principal (`10.10.10.10`) et secondaire (`10.10.10.11`) ; aucune route directe vers `VLAN-40`. |
| **`VLAN-20` (Cœur Entreprise)** | `10.10.20.0/24` | Intergiciel pointage, SIRH central, Paie et SIEM WORM | Accessible uniquement via sessions `mTLS 1.3` authentifiées depuis `VLAN-10` ; flux sortants limités aux dépôts de correctifs signés. |
| **`VLAN-40` (Coffre Clinique)** | `10.10.40.0/24` | Courtier Binaire `DPI` (`10.10.40.10`) et Base HSM (`10.10.40.50`) | Non routable depuis les réseaux internes ; accès entrant limité à l'IP de service SIRH vers le Courtier (`TCP 443`) avec filtrage `DPI`. |

---

## 3. Spécifications Matérielles et de Continuité Hors Bande

* **Interdiction du *Split-Tunneling* :** Les postes résidentiels acheminent 100 % du trafic portail via `VLAN-10` (`AES-256-GCM`), empêchant toute requête non authentifiée vers les points d'accès `HBEPA-PRES`.
* **Inspection Matérielle `DPI` :** Le pare-feu interne de couche 7 inspecte chaque paquet transitant entre `VLAN-40` et `VLAN-20` et rejette toute charge utile excédant le contrat JSON binaire à 5 clés (`serveur_rappel_clinique_simule.py`).
* **Voie de Continuité Hors Bande (`EMERGENCY_RECOVERY.md`) :** En cas de maintenance de passerelle `VLAN-10` ou de coupure FAI régionale, les participants signalent leurs horaires via le support IT vérifié et régularisent leurs heures via le `Formulaire HBEPA-303` sans pénalité.
