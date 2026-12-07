# Spécification API REST et Courtier Binaire d'Entreprise — Cadre HBEPA

**Version :** `1.0` | **Sécurité du transport :** TLS mutuel (`mTLS 1.3`) + OAuth 2.0 / OIDC (`RS256` / `ES256`)  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat API des frontières de données :** Tous les points d'accès appliquent le **Pare-Feu Opérationnel de Données HBEPA**. Les charges utiles cliniques (`Formulaire HBEPA-404`) demeurent confinées exclusivement dans le coffre-fort isolé de santé au travail (`/v1/clinical/*`). Les systèmes SIRH et Paie en aval reçoivent uniquement des chaînes binaires validées par schéma (`"Admissible"`, `"Informations supplémentaires requises"`, `"Non admissible"` ou `{"op_verified": 1}`) ainsi que les heures de présence vérifiées `HBEPA-PRES`.

---

## 1. Authentification et En-Têtes de Sécurité

Chaque requête API exige des certificats clients TLS mutuels (`mTLS 1.3`) associés à des jetons OIDC à durée de vie courte (`<= 60 min`) cloisonnés par contrôle d'accès basé sur les rôles (`RBAC`) :

```http
Authorization: Bearer <JETON_JWT_OIDC>
X-HBEPA-Gate-Scope: gate1-clinical | gate2-hris | gate3-timekeeping | gate4-payroll
X-Request-ID: <UUIDv4>
Content-Type: application/json
```

---

## 2. Points d'Accès Principaux des Portes de Validation

| Porte | Méthode et point d'accès | Appelant autorisé | Charge utile et frontière de confidentialité |
| :--- | :--- | :--- | :--- |
| **Porte 1 (Coffre clinique)** | `POST /v1/clinical/evaluations` | Référent santé au travail | Enregistre l'attestation fonctionnelle minimale (`Formulaire HBEPA-404`) dans le coffre HSM chiffré ; jamais exposé aux RH ni à la paie. |
| **Courtier Porte 1 → Porte 2** | `GET /v1/broker/eligibility/{employee_id}` | Plateforme SIRH centrale | Traverse le filtre `DPI` ; renvoie **strictement** une balise binaire plate (`op_verified` + décision binaire) sans aucun champ diagnostique. |
| **Porte 2 (Autorisation)** | `POST /v1/hris/accommodations` | Directeur conformité RH | Active le bloc fixe de `30`, `60` ou `90` jours, la plage horaire, le fuseau et la dispense des tâches de production. |
| **Porte 3 (Pointage)** | `POST /v1/timekeeping/punches` | Intergiciel de pointage | Valide l'identifiant actif du tunnel `VPN` + le jeton MFA `NIST SP 800-63 AAL2` et ajoute l'horodatage immuable `HBEPA-PRES`. |
| **Porte 3 (Rectification)** | `POST /v1/timekeeping/corrections` | Conformité RH / Sécurité | Ajoute une régularisation traçable (`Formulaire HBEPA-303`) à la chaîne SHA-256 sans écraser l'historique. |
| **Porte 4 (Flux Paie)** | `GET /v1/payroll/packets/{employee_id}` | Service de la paie | Renvoie les heures approuvées `HBEPA-PRES` et `productive_work_certified: false` ; totalement hermétique aux dossiers cliniques. |

---

## 3. Contrats JSON Validés par Schéma

### A. Réponse du Courtier Binaire Porte 1 → Porte 2 (`GET /v1/broker/eligibility/{employee_id}`)
*Toute clé JSON extérieure à ce schéma est rejetée par le Pare-Feu Opérationnel de Données (`DPI`).*

```json
{
  "employee_id": "EMP-2026-0042",
  "op_verified": 1,
  "binary_determination": "Admissible",
  "recommended_block_days": 90,
  "evaluated_at_utc": "2026-12-07T14:00:00Z"
}
```

### B. Enregistrement Authentifié de Pointage Porte 3 (`POST /v1/timekeeping/punches`)
*Interdit toute coordonnée GPS, image webcam ou mesure de frappe clavier.*

```json
{
  "employee_id": "EMP-2026-0042",
  "event_type": "POINTAGE-ARRIVEE",
  "vpn_session_id": "VPN-8F3A91C04B2E",
  "mfa_assurance_level": "NIST-800-63-AAL2",
  "labor_classification_code": "HBEPA-PRES",
  "timestamp_utc": "2026-12-07T14:00:05Z"
}
```

### C. Lot de Paie Hermétique aux Données Médicales Porte 4 (`GET /v1/payroll/packets/{employee_id}`)

```json
{
  "employee_id": "EMP-2026-0042",
  "pay_period": "2026-12-01_au_2026-12-15",
  "approved_hours": 80.0,
  "accommodation_code": "HBEPA-PRES",
  "productive_work_certified": false,
  "overtime_review_flagged": false,
  "audit_chain_hash": "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
}
```

---

## 4. Codes d'Erreur et d'Anomalie Non Punitifs

| Statut HTTP | Code d'erreur HBEPA | Comportement opérationnel et garde-fou contre la rupture |
| :---: | :--- | :--- |
| `403 Forbidden` | `HBEPA_MFA_OR_VPN_REQUIRED` | Bloque le pointage tant qu'un tunnel VPN chiffré actif et un jeton MFA AAL2 ne sont pas validés. |
| `409 Conflict` | `HBEPA_SESSION_MISMATCH_FLAG` | Dirige l'écart d'horodatage vers la file d'examen humain **`Formulaire HBEPA-SEC-01`** ; **n'entraîne jamais un licenciement automatique**. |
| `422 Unprocessable` | `HBEPA_FIREWALL_SCHEMA_VIOLATION` | Rejette toute charge utile tentant de transmettre des données médicales à travers la frontière de la Porte 1. |
