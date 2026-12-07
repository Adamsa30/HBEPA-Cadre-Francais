# FAQ Sécurité Informatique, Identité et Confidentialité — Cadre HBEPA

**Questions-Réponses Techniques pour RSSI, Architectes IAM, Prestataires IT Externes et Participants Pilotes**  
**Identifiant du document :** `TOM-SEC-FAQ-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

---

## 1. Assurance d'Identité et Vérification Sans Surveillance Intrusive

**Q1 : Comment le cadre HBEPA vérifie-t-il la présence à distance sans webcam, enregistreur de frappes ni géolocalisation GPS ?**  
**R :** Le cadre HBEPA vérifie la présence exclusivement au niveau des passerelles réseau et d'identité (`Porte 2` / `Porte 3`). Les participants s'authentifient dans un tunnel VPN d'entreprise **AES-256-GCM / mTLS 1.3** à l'aide de clés matérielles de sécurité `FIDO2 / WebAuthn` conformes aux normes **NIST SP 800-63 AAL2/AAL3** (`flags.UP = 1`, `flags.UV = 1`) ou de jetons OATH TOTP validés FIPS 140-3 (`suite_reference_technique_entreprise.md`). La capture webcam en arrière-plan, le microphone, la télémétrie de frappe clavier et les API de géolocalisation GPS/Wi-Fi sont désactivés par stratégie MDM (`SECURITY_HARDENING.md`).

**Q2 : Pourquoi les codes à usage unique par SMS ou appel vocal sont-ils interdits ?**  
**R :** Les canaux SMS et vocaux sont vulnérables au détournement de carte SIM (*SIM-swapping*) et ne prouvent pas la présence physique devant le poste géré. Le cadre HBEPA exige des clés matérielles `FIDO2 / WebAuthn` résistantes à l'hameçonnage ou une vérification de proximité locale `BLE / UWB` (`< 3 m`) (`SECURITY_HARDENING.md`).

---

## 2. Pare-Feu Opérationnel de Données et Isolation Clinique (`VLAN-40`)

**Q3 : Les administrateurs IT, prestataires externes ou responsables RH peuvent-ils interroger la base de Santé au Travail ?**  
**R :** **Non.** Les dossiers cliniques (`Formulaire HBEPA-404`) et relevés scolaires d'éducation à la conduite résident dans une base clinique cloisonnée (`VLAN-40` / `hbepa_coffre_clinique`) chiffrée au repos en **AES-256** avec des clés HSM détenues uniquement par les Référents Santé au Travail (`topologie_flux_donnees.md`). Les systèmes SIRH et de pointage communiquent uniquement via un **Courtier de Messagerie Sécurisé** filtré par inspection approfondie (`DPI`) qui supprime tout champ clinique et émet strictement `{"op_verified": 1}` (`Admissible`) ou `{"op_verified": 0}` (`specification_api.md`).

**Q4 : Quels droits d'accès détiennent les prestataires IT gérés externes (par ex. Net Help 24/7 ou Preeminent Technologies) ?**  
**R :** Conformément à `addenda_integration_operationnelle_regionale.md`, les prestataires externes disposent uniquement de droits périmétriques limités à la maintenance matérielle, aux mises à jour de sécurité du système, à l'intégrité EDR et aux audits de persistance du tunnel VPN. Ils n'ont aucun accès aux secrets d'identité IdP, aux données de paie ni au coffre clinique `VLAN-40`.

---

## 3. Gestion Non Punitive des Anomalies et Reprise après Incident

**Q5 : Que se passe-t-il en cas de coupure Internet au domicile, de déconnexion VPN ou de panne d'une clé `FIDO2` ?**  
**R :** Les anomalies techniques **n'entraînent jamais d'alerte automatique de fraude ni de licenciement**. Les sessions incomplètes ou désynchronisées activent l'indicateur `flagged_for_review = TRUE` (`schema_base_donnees.sql`), orientent l'événement vers un examen humain bienveillant (`Formulaire HBEPA-SEC-01` et `Formulaire HBEPA-303`) et placent la plage en **Maintien Administratif (`HBEPA-PRES` préservé)** pendant que la gestion des actifs IT expédie une clé ou un poste de remplacement avec enlèvement prépayé à domicile (`EMERGENCY_RECOVERY.md` et `Formulaire HBEPA-EQP-01`).

**Q6 : Comment les journaux d'audit sont-ils protégés contre toute altération par des administrateurs internes ?**  
**R :** Chaque échange d'authentification, transaction binaire `DPI`, événement de pointage et rectification administrative est enregistré dans `immutable_audit_log` sur un stockage immuable en écriture unique (`WORM`), scellé cryptographiquement par chaînage `SHA-256` (`orchestrateur_portes_hbepa.py`) et protégé par des déclencheurs interdisant toute opération `UPDATE` ou `DELETE` (`schema_base_donnees.sql`).
