# Suite de Référence Technique d'Entreprise — Cadre HBEPA

**Topologie Cryptographique de Sécurité, Validation de Présence NIST SP 800-63, Pare-Feu Opérationnel de Données, Gouvernance RACI, Logique FLSA, Formulaires d'Admission et Interface SIRH Respectueuse de la Vie Privée**  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## Module 1 : Topologie Cryptographique de la Porte de Sécurité Réseau

**Architecture de référence :** Interfaçage VPN d'entreprise et authentification multifacteurs (MFA)

```mermaid
flowchart LR
    CLIENT["Client Distant<br/>Terminal VPN avec Jeton MFA"]
    VPN["Passerelle VPN d'Entreprise<br/>Pare-feu Nouvelle Génération"]
    MFA["Serveur Auth. MFA / IdP<br/>FortiToken / Duo / Azure"]
    LAN["Réseau Local Protégé (LAN)<br/>Zone Réseau Interne de Confiance"]

    CLIENT <-->|"1. Initier (IKEv2 / TLS)"| VPN
    VPN <-->|"2. RADIUS / SAML 2.0"| MFA
    VPN -->|"3. Tunnel Établi (AES-256)"| LAN
```

### Flux Séquentiel de Vérification et de Trafic
1. **Phase 1 — Initiation du tunnel et authentification primaire :** Le client distant initie une session chiffrée (via IPsec IKEv2 ou SSL/TLS) vers la passerelle VPN d'entreprise et soumet ses identifiants principaux.
2. **Phase 2 — Délégation d'authentification :** La passerelle VPN suspend l'assemblage final du tunnel et transmet la demande de vérification d'identité au serveur MFA / fournisseur d'identité (IdP) via les protocoles sécurisés RADIUS ou SAML 2.0.
3. **Phase 3 — Défi par jeton secondaire :** Le serveur MFA vérifie les identifiants principaux, déclenche une notification push ou demande un mot de passe à usage unique basé sur le temps (TOTP) depuis le jeton matériel ou logiciel de l'utilisateur.
4. **Phase 4 — Application de la porte cryptographique :** Dès réception d'une réponse `Access-Accept` du serveur MFA, la passerelle VPN autorise la phase 2 de la négociation IPsec, instaurant le **tunnel symétrique chiffré AES-256** vers le réseau interne protégé.

### Spécifications des Composants et Matrice Protocolaire

| Composant | Protocoles et technologies | Rôle cryptographique et opérationnel |
| :--- | :--- | :--- |
| **Terminal distant** | `IPSEC / TLS`, client TOTP | Génère les identifiants principaux et les jetons cryptographiques synchronisés. Termine une extrémité de la porte réseau sécurisée. |
| **Passerelle VPN d'entreprise** | `PARE-FEU NGFW`, AES-256-GCM, SHA-384 | Agit comme gardien périmétrique. Déchiffre les données du tunnel et gère les listes de contrôle d'accès (ACL) vers les segments de confiance. |
| **Moteur de validation MFA** | `RADIUS / SAML 2.0`, OATH TOTP / API Push | Validateur centralisé d'identité. Vérifie les attributs de jeton par rapport aux matrices actives d'authentification. |
| **Zone réseau de confiance** | Segmentation VLAN, politiques Zero-Trust | Zone de destination sécurisée hébergeant les ressources centrales, strictement inaccessible tant que les portes cryptographiques et MFA ne sont pas franchies. |

---

## Module 2 : Diagrammes de Validation de Présence Alignés sur NIST SP 800-63

### 2.1 Vérification Cryptographique de Présence Utilisateur (AAL2 / AAL3)
1. **Initiation du défi d'authentification :** Le serveur émet un aléa cryptographique unique (*nonce*) via TLS vers l'appareil client.
2. **Invocation de l'authentificateur local :** Le système client communique avec l'authentificateur matériel local (clé de sécurité FIDO2 ou puce TPM) via l'API WebAuthn. **Aucune API de géolocalisation n'est sollicitée.**
3. **Test de présence utilisateur (`UP`) :** L'authentificateur demande une interaction physique locale (contact capacitif ou pression sur un bouton). *Si NON :* Échec de l'authentification. *Si OUI :* Poursuite.
4. **Test de vérification utilisateur (`UV` — optionnel pour AAL3) :** L'authentificateur vérifie localement le code PIN ou l'empreinte biométrique dans l'enclave sécurisée.
5. **Génération de l'assertion cryptographique :** L'authentificateur signe le défi avec la clé privée de l'appareil (`flags.UP = 1`, `flags.UV = 1`).
6. **Validation côté serveur :** Le serveur vérifie la signature et confirme la présence uniquement à partir des indicateurs signés. **Aucune donnée de géolocalisation n'est traitée.**

### 2.2 Vérification de Présence par Proximité Locale
1. **Établissement du canal hors bande (`OOB`) :** Le poste fixe initie une connexion ; le serveur envoie une notification push vers l'appareil mobile enregistré de l'utilisateur.
2. **Découverte sans fil locale (`BLE / UWB`) :** L'appareil mobile diffuse un identifiant éphémère à usage unique via Bluetooth LE ou Ultra-Wideband (UWB), détecté localement par le poste fixe.
3. **Contrôle du temps d'aller-retour (`RTT`) et du signal :** Le poste fixe mesure le RTT ou le RSSI afin de garantir une proximité physique (`< 3 mètres`), bloquant toute attaque par relais à distance.
4. **Transmission symétrique de preuve :** Le poste fixe confirme la réception de la balise tandis que le mobile signe la requête, prouvant la colocalisation physique sans coordonnées GPS.

### 2.3 Propriétés de Sécurité et Alignement NIST SP 800-63

| Mécanisme | Méthode de preuve de présence | Profil de confidentialité | Alignement NIST SP 800-63B |
| :--- | :--- | :--- | :--- |
| **FIDO2 / WebAuthn** | Geste capacitif sur jeton matériel ou validation biométrique locale | **Excellent :** Aucune télémétrie ni donnée géographique ne quitte la frontière sécurisée | Conforme aux niveaux AAL2 (indicateur `UP`) et AAL3 (indicateur `UV` sur matériel cryptographique) |
| **Proximité BLE / UWB** | Validation du temps de vol et de la portée entre radios locales | **Excellent :** Garantit uniquement la distance relative ; les coordonnées absolues restent totalement masquées | Satisfait aux exigences de sécurité hors bande contre le détournement de session à distance |

---

## Module 3 : Schéma du Pare-Feu Opérationnel de Données

```text
┌───────────────────────────┐      ┌────────────────────────────────────────┐      ┌───────────────────────────┐
│ ENVIRONNEMENT ADMINISTRATIF│      │     PARE-FEU OPÉRATIONNEL DE DONNÉES   │      │ ENVIRONNEMENT LOGICIEL SIRH│
│                           │      │ Inspection approfondie et filtrage     │      │                           │
│ • Annuaire Admin / IdP    │─────►│ BLOQUÉ : user_id, salaire, NIR, SQL    │─────►│ • Passerelle API SIRH     │
│ • Moteur Opérations Int.  │      │     ↓ RÉDUIT À UNE BALISE BINAIRE ↓    │      │ • Démon synchro. statuts  │
│ • Courtier Sortant        │      │ AUTORISÉ : {"op_verified": 1} ou {0}   │      │ • Base Personnel Isolée   │
└───────────────────────────┘      └────────────────────────────────────────┘      └───────────────────────────┘
```

* **Zéro fuite de données personnelles (PII) :** Aucun nom, courriel, salaire ni identifiant interne n'est transmis. Le pare-feu supprime toute variation de schéma et bloque tout champ non autorisé.
* **Cartographie d'état binaire :** Le système convertit les cycles administratifs complexes en un indicateur booléen simple (`1` pour statut actif vérifié, `0` pour statut non vérifié ou suspendu).

---

## Module 4 : Matrice RACI et Charte de Gouvernance

**Légende :** **R** = Réalise | **A** = Approuve / Décideur final | **C** = Consulté | **I** = Informé

| Processus / Tâche livrable | Ressources Humaines | Support IT | Opérations | Salarié |
| :--- | :---: | :---: | :---: | :---: |
| **1. Intégration :** Définir les exigences du poste, l'espace et le matériel | C | I | A | R |
| **1. Intégration :** Provisionner les comptes, accès d'identité et postes | I | A / R | C | I |
| **1. Intégration :** Conduire l'accueil, la revue des politiques et les avantages | A / R | I | C | R |
| **2. Opérations :** Signaler les anomalies logicielles, pannes ou dégâts matériels | I | C | I | A / R |
| **2. Opérations :** Résoudre les incidents d'infrastructure et demandes techniques | I | A / R | C | I |
| **2. Opérations :** Gérer les procédures opérationnelles (SOP) et flux | C | I | A / R | C |
| **3. Gouvernance :** Appliquer la sécurité, la conformité et les enquêtes d'incident | C | A / R | C | I |
| **3. Gouvernance :** Traiter les violations de politique, griefs et médiations | A / R | I | C | C |
| **3. Gouvernance :** Révoquer les accès et récupérer le matériel lors du départ | C | R | A | I |

* **Mandats d'escalade :** Les **RH** pilotent la conformité et la médiation ; le **Support IT** résout les pannes matérielles et alertes de sécurité ; les **Opérations** gèrent les flux ; le **Salarié** signale les limites techniques à l'IT et les limites fonctionnelles aux Opérations.

---

## Module 5 : Modèles Logiques de Suivi du Temps (Alignement FLSA)

| Étape / Intervalle | Télémétrie technique / Déclencheur | Statut juridique FLSA | Impact opérationnel et logique |
| :--- | :--- | :--- | :--- |
| **Étape 1 : Initiation de session** | Authentification ; émission jeton JWT/OAuth ; paquets de maintien | Présumé *« Suffer or Permit to Work »* (`29 U.S.C. § 203(g)`) | Initialise l'horloge continue de la journée de travail |
| **Étape 2 : Activité persistante** | Paquets réseau actifs, appels API et jetons de présence périodiques | Temps indemnisable (règle de journée continue) | Cumule les heures quotidiennes/hebdomadaires ; pauses courtes (`< 20 min`) incluses |
| **Étape 3 : Évaluation d'exemption** | Le *déclencheur de production* analyse les indicateurs d'activité | Contrôle d'exemption (`29 C.F.R. § 541.201`) | Distingue les indicateurs de production non exemptés du suivi d'aménagement/administratif |
| **Étape 4 : Expiration de session** | Expiration du jeton, déconnexion manuelle ou inactivité prolongée | Fin de la journée indemnisable | Clôture le journal actif et génère un relevé conforme pour la paie |

---

## Module 6 : Modèle Normalisé de Demande d'Aménagement Raisonnable

### Reasonable Accommodation Request Brief (Employee Submission Template)
* **Employee & Role Info:** Full Name | Employee ID | Job Title | Department/Team | Supervisor | Email/Phone
* **Category Requested:** `[ ]` Ergonomic/Physical Equipment | `[ ]` Technology/Assistive Software | `[ ]` Modified Work Schedule | `[ ]` Hybrid/Remote Work Layout | `[ ]` Facilities/Structural Modification | `[ ]` Policy Modification / HBEPA
* **Justification & Proposal:**
  1. Identify specific job functions or workplace activities requiring accommodation.
  2. Describe the specific accommodation, layout change, or tool proposed.
  3. Explain how this modification assists in maintaining employment or performing essential functions.
* **Documentation & Acknowledgement:**
  * Supporting medical documentation attached validating functional limitations.
  * Interactive Process Agreement acknowledged (Employee Signature & Date).

---

## Module 7: Technical Operations Manual & Training Framework (`TOM-2026-v1.4`)

| System Module | Primary Owner | Critical Function | SLA Threshold |
| :--- | :--- | :--- | :--- |
| **Identity Management** | Corporate IT | OAuth2 & Active Directory synchronization | `99.99%` Uptime |
| **Talent Provisioning** | HR Operations | Employee record ingestion & offboarding logs | `< 2 Hour` Sync |
| **Secure Terminals** | Corporate IT | MDM configuration and remote wiping | Immediate Response |

* **Sequential Operations Playbook:**
  * **Step 3.1 (Initialization):** Trigger core script engine via management console (`sys-init --prod`) verified through IT Identity Node.
  * **Step 3.2 (Governance Review):** Route automated metadata output to HR Compliance systems before activating operational user profiles.
  * **Step 3.3 (Final Auditing):** Archive execution logs into immutable block storage and broadcast confirmation metrics.
* **Facilitator Scripts:** **IT Facilitator** demonstrates zero-touch provisioning without manual file parsing; **HR Onboarding Facilitator** verifies regional data privacy rules prior to activation.

---

## Module 8: HRIS Interface Framework — Authenticated Presence Status

* **Privacy-by-Design Core Pillars:**
  * **Zero Environmental Monitoring:** No video feeds, microphone access, desktop screensharing, or webcam snapshots.
  * **Cryptographic Verification:** Physical presence is validated locally via hardware keys (`FIDO2` tokens) and transmitted as a binary flag.
  * **Abstracted State:** Statuses display availability (`AUTHENTICATED`, `AWAY (IDLING)`, `OFFLINE`) without keystroke tallies, mouse paths, or room telemetry.

### Granular HR Specialist Audit View vs. Omitted Telemetry

| What the HR Specialist / Manager Sees | What is Intentionally Obfuscated / Omitted |
| :--- | :--- |
| Cryptographic handshake flag confirming a physical FIDO2 security token is acknowledged at the workstation | Webcam or video frames verifying posture, appearance, or home environment |
| Abstracted state toggles (`Active`, `Idle`, `Paused`) mapped against core available hours | Keystroke logs, mouse pointer paths, or auxiliary monitor application windows |
| Verification that the system connection complies with internal security rules (`Camera/Mic Fully Disabled`) | Precise GPS coordinates, local Wi-Fi SSID scans, or household network mapping |
