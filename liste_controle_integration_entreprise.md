# Liste de Contrôle d'Intégration en Entreprise et de Lancement Participant — Cadre HBEPA

**Liste de Vérification Multi-Portes pour la Conformité RH, la Santé au Travail, la Sécurité IT, la Paie et le Participant**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de confidentialité et de dignité lors de l'intégration :** Une période d'aménagement HBEPA ne peut être activée tant que les quatre portes interfonctionnelles n'ont pas confirmé la **Ségrégation Médicale Stricte**, la **Fourniture d'Équipement Sans Frais à la Charge du Salarié**, le **Verrouillage Anti-Surveillance des Terminaux** et le **Codage Transparent de Paie `HBEPA-PRES`**.

---

## Étape 1 : Coffre Clinique Porte 1 et Frontière de Confidentialité (Santé au Travail Uniquement)

- [ ] **Autorisation limitée de communication signée (`formulaire_autorisation_isolation_donnees_hipaa.md`) :** Le participant signe le consentement limité autorisant les praticiens traitants à transmettre uniquement les pièces strictement nécessaires au Référent Santé au Travail isolé (`VLAN-40`).
- [ ] **Certification fonctionnelle du clinicien enregistrée (`Formulaire HBEPA-404`) :** Le professionnel de santé agréé confirme l'obstacle fonctionnel ou de mobilité et recommande un bloc de stabilisation de **30, 60 ou 90 jours**.
- [ ] **Vérification du relevé d'éducation à la conduite (le cas échéant) :** Le relevé scolaire attestant l'absence historique de formation à la conduite est conservé exclusivement dans le coffre clinique chiffré HSM (`hbepa_coffre_clinique.clinical_submissions`).
- [ ] **Routage binaire via le Courtier DPI :** La Santé au Travail transmet strictement `"Admissible"` (`{"op_verified": 1}`) à la conformité RH sans aucune pièce diagnostique.

---

## Étape 2 : Accord d'Aménagement Porte 2 et Addenda Juridique (Conformité RH)

- [ ] **Accord principal d'aménagement signé (`Formulaire HBEPA-101`) :** L'accord écrit précise la plage horaire quotidienne, le fuseau horaire IANA, la durée fixe d'évaluation (`30`, `60` ou `90` jours), le maintien des avantages sociaux et la **Dispense Explicite des Quotas de Production**.
- [ ] **Addenda de conformité juridictionnelle joint (`Formulaire HBEPA-505`) :** **Voie A (État de l'Indiana)** ou **Voie B (Juridiction personnalisée)** signé pour la périodicité de paie, les heures supplémentaires et les retenues fiscales.
- [ ] **Calendrier des contrôles à 30 / 60 / 90 jours programmé (`Formulaire HBEPA-202`) :** Déclencheur automatisé de recertification à `J-14` (`TOM-2026-v1.5`) et **Garde-Fou Humain contre le Licenciement** activés dans le SIRH (`hbepa_coeur_entreprise.accommodation_profiles`).
- [ ] **Droits de recours et de grief remis (`Formulaire HBEPA-606`) :** Le participant reçoit la notice écrite relative au délai de recours interne de 15 jours ouvrés et à la protection contre toute mesure de rétorsion.

---

## Étape 3 : Déploiement Zero-Trust des Terminaux et du Réseau Porte 3 (Sécurité IT)

- [ ] **Matériel expédié sans frais pour le participant (`Formulaire HBEPA-EQP-01`) :** Poste de travail géré, clé matérielle de sécurité `FIDO2 / WebAuthn` et forfait mensuel Internet fournis avec un **kit de retour prépayé avec enlèvement à domicile** (aucun déplacement requis).
- [ ] **Durcissement anti-surveillance du poste vérifié (`SECURITY_HARDENING.md`) :** La stratégie MDM confirme le chiffrement intégral du disque, la protection EDR et le **verrouillage matériel de la webcam, du microphone, de l'enregistrement des frappes clavier et de la géolocalisation GPS**.
- [ ] **Identité et tunnel VPN testés (`NIST SP 800-63 AAL2/AAL3`) :** Le participant valide la connexion VPN `mTLS 1.3` / `AES-256-GCM` et l'authentification par clé matérielle `FIDO2` sans anomalie.

---

## Étape 4 : Isolation de la Paie Porte 4 et Formation des Parties Prenantes (Paie et Opérations)

- [ ] **Code de paie `HBEPA-PRES` paramétré (`rapprochement_hebdomadaire.py`) :** Le service de la paie active le code **`HBEPA-PRES`** (*Temps d'aménagement approuvé pour la préservation de l'emploi*) avec `travail_productif_certifie = FALSE` et l'alerte de contrôle au-delà de `40,0 h/semaine`.
- [ ] **Formation du participant et de l'encadrement achevée (`Formulaire HBEPA-TRN-01 v2`) :** Le participant réalise le parcours quotidien de pointage en 5 étapes ; les supérieurs hiérarchiques signent la charte des **Actions Managériales Interdites** (aucune exigence de quota ni surveillance intrusive).
- [ ] **Événement initial d'audit WORM vérifié (`schema_base_donnees.sql`) :** L'événement d'intégration est scellé dans `hbepa_coeur_entreprise.immutable_audit_log` avec chaîne de hachage `SHA-256` validée.
