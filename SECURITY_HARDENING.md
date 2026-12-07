# Durcissement de la Sécurité d'Entreprise et Référentiel Cryptographique — Cadre HBEPA

**Isolation Réseau Zero-Trust, Assurance d'Identité NIST SP 800-63 AAL2/AAL3, Règles de Pare-Feu par Inspection Approfondie (DPI) et Stockage d'Audit Immuable WORM**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de sécurité et de protection de la vie privée :** Chaque contrôle technique de l'architecture de référence HBEPA est conçu pour atteindre un niveau élevé d'assurance cryptographique (`NIST SP 800-63 AAL2/AAL3`) **sans introduire de surveillance intrusive du salarié**. La capture webcam continue, l'écoute microphone, l'enregistrement des frappes clavier et la géolocalisation GPS sont strictement interdits au niveau du terminal, de la passerelle et des règles internes.

---

## 1. Référentiel de Transport Cryptographique et d'Assurance d'Identité

| Couche de contrôle | Norme obligatoire de durcissement | Configurations faibles interdites |
| :--- | :--- | :--- |
| **Transport et tunnel VPN (`Porte 2`)** | **IPsec IKEv2** ou **TLS mutuel (`mTLS 1.3`)** avec chiffrement **AES-256-GCM**, hachage d'intégrité **SHA-384** et confidentialité persistante ECDHE (PFS) | TLS 1.0/1.1, SSLv3, échange de clés RSA statique, chiffrement en mode CBC ou contournement *split-tunnel* pour le portail de pointage |
| **Authentification et MFA (`NIST SP 800-63`)** | Clés matérielles de sécurité **FIDO2 / WebAuthn** de niveau **AAL2 / AAL3** (`flags.UP = 1`, `flags.UV = 1`) ou jetons OATH TOTP validés FIPS 140-3 via SAML 2.0 / OIDC (jetons JWT signés `RS256` / `ES256`) | Authentification par SMS/appel vocal, mots de passe statiques sans MFA ou jetons JWT non signés |
| **Cycle de vie des sessions et durée des jetons** | Jetons d'accès OIDC à durée de vie courte (`<= 60 minutes`) liés à l'état actif du tunnel VPN ; révocation automatique en cas de rejeu anormal (`Formulaire HBEPA-SEC-01`) | Cookies de session à durée illimitée ou points d'accès API de pointage non authentifiés |

---

## 2. Pare-Feu Opérationnel de Données et Durcissement du Coffre-Fort Clinique (`Porte 1`)

Afin de garantir une **Ségrégation Médicale Stricte** (`RGPD Art. 5(1)(c)`, `HIPAA 45 C.F.R. Parties 160 et 164` et `Ind. Code § 24-4.9`), les équipes d'infrastructure doivent isoler la **Base de données du Référent Santé au Travail** derrière un VLAN non routable et un **Courtier de Messagerie Sécurisé** :

1. **Filtrage strict du schéma par inspection approfondie (`DPI`) :** Le trafic sortant du coffre-fort clinique traverse un filtre DPI qui rejette toute clé JSON extérieure au schéma binaire autorisé, émettant exclusivement `{"op_verified": 1}` (`Admissible`) ou `{"op_verified": 0}` (`Non admissible` / `Informations supplémentaires requises`).
2. **Chiffrement au repos et gestion des clés :** Les dossiers cliniques et relevés scolaires d'éducation à la conduite (`Formulaire HBEPA-404`) doivent être chiffrés au repos en **AES-256** à l'aide de clés dédiées hébergées sur module matériel de sécurité (HSM), accessibles uniquement aux Référents Santé au Travail — jamais partagées avec le SIRH, la paie ni les prestataires IT externes.
3. **Zéro mise en cache locale sur le poste :** Les terminaux fournis (`Formulaire HBEPA-EQP-01`) doivent bloquer la mise en cache locale du navigateur et tout téléchargement hors ligne depuis les portails cliniques.

---

## 3. Durcissement des Terminaux et Contrôle Anti-Surveillance (`Formulaire HBEPA-EQP-01`)

Avant d'expédier un poste géré ou client léger au domicile d'un participant, la gestion des actifs IT doit vérifier et valider les paramètres suivants :

* **Intégrité du système et protection EDR :** Mises à jour de sécurité automatisées, protection EDR contre les logiciels malveillants, chiffrement intégral du disque (BitLocker / FileVault) et verrouillage automatique de session (`15 minutes`).
* **Verrouillage matériel de télémétrie :** Les stratégies de groupe / MDM désactivent explicitement l'activation en arrière-plan de la webcam, l'accès au microphone, les compteurs de frappes clavier et les API de géolocalisation GPS/Wi-Fi (`navigator.geolocation` bloqué).
* **Principe du moindre privilège (RBAC) :** Les participants utilisent des comptes utilisateurs standard sans droits d'administrateur ; les prestataires IT externes (`Net Help 24/7`, `Preeminent Technologies`) disposent uniquement de droits de maintenance périmétrique sans accès aux annuaires d'identité IdP ni aux bases de paie.

---

## 4. Piste d'Audit Immuable et Stockage WORM (`Porte 3`)

* **Chaînage cryptographique par hachage :** Chaque transition de porte, échange VPN/MFA, événement de pointage et rectification administrative (`Formulaire HBEPA-303`) est ajouté à un journal d'audit immuable (`JournalAuditImmuable` dans `orchestrateur_portes_hbepa.py`) chaîné par empreintes **SHA-256**.
* **Conservation en écriture unique et lecture multiple (`WORM`) :** Les journaux SIEM sont répliqués sur un stockage immuable verrouillé empêchant tout administrateur système ou responsable RH de modifier ou supprimer silencieusement les horodatages historiques de présence.
