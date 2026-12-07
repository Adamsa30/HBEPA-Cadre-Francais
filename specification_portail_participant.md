# Spécification UI/UX et d'Accessibilité du Portail Participant — Cadre HBEPA

**Interface Accessible WCAG 2.2 AA, Téléversement Direct vers le Coffre Clinique `VLAN-40` et Accès Transparent aux Journaux d'Audit**  
**Identifiant du document :** `UI-SPEC-USER-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de dignité et d'accessibilité du participant :** Le Portail Participant HBEPA est conçu pour les personnes confrontées à une fatigue chronique épisodique, à une sensibilité neurologique ou visuelle ou à des barrières neurodéveloppementales. L'interface respecte la norme **`WCAG 2.2 Niveau AA`**, exclut tout chronomètre anxiogène ou tableau de quotas, achemine les pièces cliniques (`Formulaire HBEPA-404`) directement dans le **Coffre Clinique isolé `VLAN-40`** (sans aucun accès RH ou managérial) et offre un accès direct à la régularisation **`Formulaire HBEPA-303`** et aux recours **`Formulaire HBEPA-606`**.

---

## 1. Vues Principales du Portail Participant et Routage de Confidentialité

| Vue / Module du portail | Fonctionnalités pour le participant | Frontière réseau et confidentialité |
| :--- | :--- | :--- |
| **1. Connexion matérielle MFA (`NIST SP 800-63 AAL2/AAL3`)** | Authentification en un geste via clé de sécurité `FIDO2 / WebAuthn` ou jeton OATH FIPS 140-3 dans le tunnel VPN `AES-256-GCM`. | Termine sur l'IdP du `VLAN-10` ; affiche le badge `Caméra/Micro/GPS Désactivés`. |
| **2. Carte quotidienne de pointage et de présence** | Affiche l'horaire écrit (`approved_start_time` – `approved_end_time`), le fuseau horaire IANA et deux boutons simples **Début de poste / Fin de poste** sous **`HBEPA-PRES`**. | Enregistre uniquement les horodatages de présence (`productive_work_certified = FALSE`) dans le `VLAN-20` ; zéro webcam ni frappe clavier. |
| **3. Téléversement direct vers le coffre clinique (`Formulaire HBEPA-404`)** | Zone de dépôt chiffrée pour les attestations cliniques, renouvellements de télésanté et relevés scolaires d'éducation à la conduite. | Transmet **directement** vers `POST /v1/clinical/evaluations` dans le **`VLAN-40`** (`hbepa_coffre_clinique`) ; zéro cache local ; aucun accès RH/manager. |
| **4. Assistant de maintien protecteur (`Formulaire HBEPA-303`)** | Signale toute plage placée en **Maintien Administratif (`HBEPA-PRES` préservé)** après une coupure FAI/électricité et permet de déclarer les heures hors bande. | Ajoute une régularisation traçable au journal WORM `SHA-256` sans pénalité d'assiduité. |
| **5. Consultation d'audit en lecture seule et recours (`Formulaire HBEPA-606`)** | Permet de télécharger une copie en lecture seule de ses journaux VPN/pointage et de déposer un recours indépendant sous 15 jours ouvrés. | Garantit la transparence des droits de la défense et la protection contre toute rétorsion (`Formulaire HBEPA-202`). |

---

## 2. Normes d'Accessibilité et de Faible Charge Cognitive (`WCAG 2.2 AA`)

* **Confort sensoriel et cognitif :** Mode sombre/clair à contraste élevé (ratio `>= 4,5:1`), animations réduites par défaut (`prefers-reduced-motion`), libellés clairs et bienveillants (`"Protégé — Paie Active"`), et compatibilité complète lecteurs d'écran (`ARIA`) et navigation clavier.
* **Absence de chronomètres stressants ou de quotas :** Le renouvellement des jetons de session s'effectue silencieusement via `mTLS 1.3` sans alerte intrusive, et le portail n'affiche **aucun** quota de rendement ni classement comparatif.
