# Plan de Présentation pour Symposium Académique et Audition Politique

**Titre :** Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Dissocier la Continuité Professionnelle de la Production Immédiate par une Architecture à Trois Portes Respectueuse de la Vie Privée  
**Présentatrice et architecte principale :** Anna Rashae Adamina (Avon, Indiana, États-Unis)  
**Identifiant du document :** `SYMP-OUTLINE-v1.0` | **Format :** Intervention magistrale / table ronde de 20 minutes + 10 minutes de questions-réponses  
**Série DOI Zenodo :** [`10.5281/zenodo.24776986`](https://zenodo.org/records/24278485) (`v7.0`) | [`10.5281/zenodo.24848159`](https://zenodo.org/records/24848159) (édition française) | Concept : `24218017`

---

## 1. Structure Détaillée de la Présentation (10 Diapositives)

| Diapo | Section et durée | Points clés et supports visuels | Artefacts de référence |
| :---: | :--- | :--- | :--- |
| **01** | **Titre et attribution archivistique** (`1 min`) | Présenter HBEPA v7.0, les DOI Zenodo (`10.5281/zenodo.24776986` / `24848159`), les dépôts bilingues libres d'accès et les soumissions institutionnelles. | `annonce_publication_v7.md` et `resume_academique.md` |
| **02** | **L'impasse du « tout ou rien » productif** (`2 min`) | Comparer les modèles classiques d'adaptation des tâches (ADA / Equality Act) face aux affections chroniques fluctuantes, barrières neurodéveloppementales et déficits de mobilité. | `note_legislative_flsa.md` |
| **03** | **Concept clé : Préservation de l'emploi** (`2 min`) | Définir le *Temps d'aménagement approuvé pour la préservation de l'emploi* (`HBEPA-PRES`) durant des blocs fixes de **30, 60 ou 90 jours** sans fausse certification. | `suite_formulaires_operationnels.md` (`Formulaire HBEPA-101`) |
| **04** | **Architecture de contrôle en trois portes** (`3 min`) | Détailler la séquence Porte 1 (Pare-feu clinique), Porte 2 (Autorisation et dispense de quotas), Porte 3 (Présence cryptographique) et Porte 4 (Paie). | `topologie_flux_donnees.md` et `topologie_reseau.md` |
| **05** | **Porte 1 : Pare-feu opérationnel (`VLAN-40`)** (`2 min`) | Montrer comment le `Formulaire HBEPA-404` et les relevés scolaires restent isolés dans un coffre HSM, n'émettant que `{"op_verified": 1}` via filtre `DPI`. | `manuel_operations_sante_travail.md` et `serveur_rappel_clinique_simule.py` |
| **06** | **Porte 3 : Sécurité Zero-Trust sans surveillance** (`2 min`) | Opposer **NIST SP 800-63 AAL2/AAL3** (`FIDO2` + VPN `AES-256-GCM`) à l'interdiction stricte des webcams, enregistreurs de frappes et traceurs GPS. | `SECURITY_HARDENING.md` et `faq_securite_informatique.md` |
| **07** | **Conformité FLSA et audit salarial** (`2 min`) | Expliquer la codification transparente `HBEPA-PRES` (`productive_work_certified = FALSE`), l'alerte `> 40,0 h/semaine` et les journaux WORM `SHA-256`. | `rapprochement_hebdomadaire.py` et `schema_base_donnees.sql` |
| **08** | **Dignité humaine et garde-fou non-licenciement** (`2 min`) | Présenter la recertification à `J-14`, la **période de grâce de 14 jours**, le maintien sur coupure FAI, le matériel sans déplacement et les recours `Formulaire HBEPA-606`. | `demon_recertification_porte4.md` et `EMERGENCY_RECOVERY.md` |
| **09** | **Projet de loi modèle et pilote de 12 mois** (`2 min`) | Présenter la *Loi HBEPA* (`formulaire_proposition_loi_congres.md`), l'étude ministérielle de 180 jours, le crédit d'impôt (25 %–50 %) et le pilote en 5 phases. | `suivi_deploiement_pilote.md` |
| **10** | **Pile technique ouverte et questions-réponses** (`2 min + Q&R`) | Démonstration des prototypes Python/SQL et du contrôle CI GitHub Actions ; appel aux partenariats cliniques juridiques, laboratoires RH et législateurs. | `simuler_session_bout_en_bout.py` et `CONTRIBUTING.md` |

---

## 2. Questions-Clés pour les Tables Rondes et Modérateurs

1. **Droit du travail et du handicap :** *En quoi la séparation entre maintien dans l'emploi fondé sur la présence (`HBEPA-PRES`) et quotas habituels de production protège-t-elle l'employeur contre tout risque de fausse déclaration tout en élargissant le maintien au-delà de la simple adaptation des tâches ?*
2. **Vie privée et cybersécurité :** *Comment le courtier binaire `DPI` du `VLAN-40` empêche-t-il toute fuite de diagnostic médical tout en assurant une traçabilité cryptographique conforme à `NIST SP 800-63 AAL2` ?*
3. **Dignité humaine et gouvernance :** *Pourquoi les garde-fous codés contre le licenciement automatique, les périodes de grâce de 14 jours et la logistique matérielle à domicile sans déplacement sont-ils indispensables aux travailleurs confrontés à une maladie chronique ou à l'exclusion de mobilité ?*
