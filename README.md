# Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) — Cadre Francophone

[![Audit Automatisé HBEPA](https://github.com)](https://github.com)
[![Zenodo Francophonie](https://shields.io)](https://zenodo.org)
[![Licence: CC BY 4.0](https://shields.io)](https://creativecommons.org)
[![English Edition](https://shields.io)](https://github.com)

**Cadre politique ouvert, proposition législative modèle (*Loi HBEPA*) et architecture technique de référence Zero-Trust conçus pour préserver l'emploi actif et la couverture santé durant des blocs fixes de stabilisation de 30, 60 ou 90 jours sans surveillance intrusive des salariés.**

**Architecte principale :** Anna Rashae Adamina (Avon, Indiana, États-Unis)  
* **Zenodo (Édition française) :** [zenodo.org/records/24848159](https://zenodo.org/records/24848159)
* **GitHub (Dépôt français) :** [https://github.com/Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais)
* **GitHub (Dépôt anglais) :** [https://github.com/Adamsa30/HBEPA-Framework](https://github.com/Adamsa30/HBEPA-Framework)
* **Site officiel :** [https://sites.google.com/view/hbepapolicyframework/home](https://sites.google.com/view/hbepapolicyframework/home)
* **Pétition publique (Change.org) :** [c.org/2cn6QHVvCb](https://c.org/2cn6QHVvCb)

## Architecture de Contrôle Opérationnel à Trois Portes

1. **Porte 1 — Pare-feu des données opérationnelles et validation médicale :** Les justificatifs médicaux sont examinés de manière confidentielle par un professionnel de la santé au travail selon le principe d'information minimale, transmettant uniquement un statut binaire (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`) aux ressources humaines, tout en maintenant les dossiers cliniques strictement séparés de la paie.
2. **Porte 2 — Autorisation d'aménagement et exemption des quotas de production :** L'approbation écrite de l'employeur définit les horaires à distance, les blocs d'évaluation fixes de 30, 60 ou 90 jours, le maintien des avantages sociaux et la levée explicite des objectifs de production afin que les heures d'aménagement ne soient jamais présentées comme du travail productif ordinaire.
3. **Porte 3 — Sécurité cryptographique du réseau et suivi transparent des présences :** L'authentification multifacteurs (MFA conforme à la norme **NIST SP 800-63 AAL2**) et les journaux de session VPN d'entreprise sécurisés attestent de la *Durée d'aménagement approuvée pour la préservation de l'emploi* sans surveillance invasive continue de la localisation ou par vidéo.
4. 
| [`DEPLOYMENT.md`](DEPLOYMENT.md) | Guide de déploiement en production pour environnements SIRH, IdP, VPN et coffre clinique |
| [`EMERGENCY_RECOVERY.md`](EMERGENCY_RECOVERY.md) | Plan de continuité d'activité, bascule VPN `< 2h`, pointage hors bande et reprise après incident |

### 4. Spécifications UI/UX, Notifications et Déploiement Pilote (8 Fichiers)

| Fichier | Description |
| :--- | :--- |
| [`specification_portail_participant.md`](specification_portail_participant.md) | Spécification UI/UX accessible `WCAG 2.2 AA` du Portail Participant et dépôt direct `VLAN-40` |
| [`specification_tableau_bord_gestion.md`](specification_tableau_bord_gestion.md) | Spécification du tableau de bord de gestion et conformité RH (`UI-SPEC-MGMT-v1.0`) |
| [`notifications_portail.md`](notifications_portail.md) | Modèles de notifications non coercitives du portail et alertes hors bande (`NOTIF-PORTAL-v1.0`) |
| [`suivi_deploiement_pilote.md`](suivi_deploiement_pilote.md) | Feuille de route en cinq phases du programme pilote volontaire de 12 mois (`PILOT-TRK-12M-v1.0`) |
| [`proposition_programme_pilote.md`](proposition_programme_pilote.md) | Charte institutionnelle de programme pilote en entreprise et clinique universitaire |
| [`matrice_attenuation_risques.md`](matrice_attenuation_risques.md) | Registre des risques d'entreprise et matrice des contrôles préventifs/détectifs (`RISK-MTX-v1.0`) |
| [`addenda_integration_operationnelle_regionale.md`](addenda_integration_operationnelle_regionale.md) | Addenda d'intégration opérationnelle (partenaires de santé, prestataires IT gérés et paie) |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Règles de contribution libre, interdiction stricte de données personnelles et relecture par les pairs |

### 5. Projets Législatifs, Temps de Travail et Droit Comparé (9 Fichiers)

| Fichier | Description |
| :--- | :--- |
| [`formulaire_proposition_loi_congres.md`](formulaire_proposition_loi_congres.md) | Projet de texte législatif modèle (*Loi sur l'Aménagement pour la Préservation de l'Emploi à Domicile*) |
| [`document_concept_legislatif.md`](document_concept_legislatif.md) | Exposé des motifs législatifs, définitions statutaires et mécanismes de crédits d'impôt |
| [`note_legislative_flsa.md`](note_legislative_flsa.md) | Note législative alignant la présence `HBEPA-PRES` sur le droit fédéral du travail (`FLSA`) |
| [`conformite_temps_travail_paie.md`](conformite_temps_travail_paie.md) | Analyse détaillée de conformité `FLSA` (`29 U.S.C. § 201`) et de tenue des registres de paie |
| [`faq_supplementaire_paie_fiscalite.md`](faq_supplementaire_paie_fiscalite.md) | FAQ supplémentaire sur le codage `HBEPA-PRES`, l'audit salarial et l'intégration fiscale |
| [`note_conformite_technique.md`](note_conformite_technique.md) | Synthèse de conformité réglementaire (`ADA`, `HIPAA`, `FLSA`, `NIST SP 800-63` et `RGPD`) |
| [`note_jurisprudence_transatlantique.md`](note_jurisprudence_transatlantique.md) | Étude comparative entre le droit américain (`ADA`/`HIPAA`) et européen/britannique (`RGPD`/`Equality Act`) |
| [`programme_recherche_juridique.md`](programme_recherche_juridique.md) | Questions ouvertes de recherche juridique pour cliniques du travail et droit comparé |
| [`annonce_publication_v7.md`](annonce_publication_v7.md) | Annonce officielle de publication Zenodo v7.0 (`10.5281/zenodo.24776986`) et des dépôts bilingues |

### 6. Articles Académiques, FAQ, Symposiums et Diffusion Institutionnelle (16 Fichiers)

| Fichier | Description |
| :--- | :--- |
| [`document_de_travail_v1_0_1.md`](document_de_travail_v1_0_1.md) | Document de travail académique complet (`v1.0.1`, Zenodo `24848159`) |
| [`resume_academique.md`](resume_academique.md) | Résumé académique normalisé, mots-clés et notices de citation APA / Juridique / BibTeX |
| [`questions_recherche_academique.md`](questions_recherche_academique.md) | Questions de recherche empirique et interdisciplinaire pour chercheurs et doctorants |
| [`programme_recherche_legislatif.md`](programme_recherche_legislatif.md) | Programme d'évaluation empirique pluriannuel (santé, économie du travail et IHM) |
| [`cadre_chercheur_decideur.md`](cadre_chercheur_decideur.md) | Guide d'évaluation à double volet pour chercheurs académiques et analystes parlementaires |
| [`faq_fondements_politiques.md`](faq_fondements_politiques.md) | FAQ politique fondamentale sur le maintien dans l'emploi, la mobilité et les garanties employeur |
| [`faq_architecture_synthese.md`](faq_architecture_synthese.md) | Synthèse architecturale d'une page et FAQ de référence rapide |
| [`faq_technique.md`](faq_technique.md) | FAQ d'ingénierie sur l'intégration SIRH, le filtrage `DPI` et la paie `HBEPA-PRES` |
| [`faq_securite_informatique.md`](faq_securite_informatique.md) | FAQ RSSI et IAM sur les clés matérielles `FIDO2`, l'isolation `VLAN-40` et l'anti-surveillance |
| [`plan_presentation_symposium.md`](plan_presentation_symposium.md) | Plan de présentation en 10 diapositives pour symposium académique et audition politique |
| [`presentation_orale.md`](presentation_orale.md) | Argumentaire exécutif et trame d'intervention orale auprès des parties prenantes |
| [`plan_document_reference.md`](plan_document_reference.md) | Table des matières architecturale générale et taxonomie croisée des documents |
| [`extension_portefeuille.md`](extension_portefeuille.md) | Feuille de route des archives Zenodo, éditions bilingues et modules open-source |
| [`registre_campagne_institutionnelle.md`](registre_campagne_institutionnelle.md) | Registre de diffusion auprès des associations de personnes handicapées, cliniques juridiques et élus |
| [`registre_campagne_patroncity.md`](registre_campagne_patroncity.md) | Dossier de campagne civique et de plaidoyer politique |
| [`registre_suivi_france.md`](registre_suivi_france.md) | Journal de suivi des correspondances institutionnelles et soumissions francophones |

### Projets Législatifs Modèles, Feuille de Route et Clauses de Protection Juridique (`22 décembre 2026`)

| Titre du document | Référence | DOI Zenodo | Résumé |
| :--- | :---: | :---: | :--- |
| **Loi de légalisation de l'aménagement HBEPA — Projet législatif modèle** | `HBEPA-STAT-2026-V1` | [`10.5281/zenodo.25529642`](https://zenodo.org/records/25529642) | Codifie le temps d'aménagement `HBEPA-PRES`, les crédits d'impôt employeurs (`25 %–50 %`), l'isolation médicale `VLAN-40` et les garanties contre le licenciement automatisé (`DOI concept : 10.5281/zenodo.25529641`). |
| **FAQ de conformité juridique et de protection contre la fraude salariale** | `HBEPA-SAFEHARBOR-FAQ-V1` | [`10.5281/zenodo.25529925`](https://zenodo.org/records/25529925) | Guide de protection juridique (« safe harbor ») distinguant la falsification illicite du temps de travail de la présence autorisée sous accord bilatéral `Formulaire HBEPA-101` / `HBEPA-PRES`. |
| **Loi de 2026 sur la préservation de l'emploi à domicile et le maintien de la main-d'œuvre** | `119e Congrès, 2e sess.` | [`10.5281/zenodo.25536887`](https://zenodo.org/records/25536887) | Texte législatif modèle modifiant le titre I de l'`ADA` (`Art. 102A`) et le `FLSA` (`Art. 3(o)`), instaurant un programme pilote de 12 mois et un crédit d'impôt employeur de `35 %`. |
| **Feuille de route de mise en œuvre et note d'information opérationnelle** | `HBEPA-ROADMAP-V1` | [`10.5281/zenodo.25537268`](https://zenodo.org/records/25537268) | Guide à double voie présentant le parrainage législatif (`Voie A`), l'adoption volontaire en entreprise via les `Formulaires 101/303/505` (`Voie B`) et les dispositifs juridiques existants. |
* **Architecture système et flux de données :** [`ARCHITECTURE.md`](ARCHITECTURE.md) — Spécification complète de l'entrée sécurisée mTLS 1.3, de la journalisation d'audit SIEM/WORM, de la transmission cloisonnée SIRH/Paie et de la frontière clinique sans données médicales.

### Sensibilisation des collectivités locales et municipales (25 décembre 2026)

| Date | Destinataire / Bureau | Contact / Canal | Contenu de la soumission | Statut |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-25 | **Conseil municipal d'Avon** (D. Lowden, J. Puckett, S. Eisenbarth, R. Pope, G. Zusan) | Courriel (`avonindiana.gov`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (04 h 20 EST) |
| 2026-12-25 | **Conseil municipal de Danville** (D. Potter, B. Doub, G. Irby, M. Chatham, C. Gearld) | Courriel (`danvillein.gov`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (04 h 27 EST) |
| 2026-12-25 | **Conseil municipal et de comté d'Indianapolis** (M. Lewis, J. Barth, J. Evans, R. Allen, D. Boots, A. Nielsen, J. Brown, K. Graves, L. Robinson, R. Gibson, C. Perkins) | Courriel (`indy.gov` + `City-County.Council@indy.gov`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (04 h 32 EST) ; réponses automatiques enregistrées (Dist. 8 et 13) |
| 2026-12-25 | **Bureau du maire d'Indianapolis Joe Hogsett** | Courriel (`info@joehogsett.com`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (04 h 34 EST) |
| 2026-12-25 | **Conseil d'Indianapolis — Suivi direct** (Conseiller J. Brown, Dist. 13 ; Conseiller R. Gibson, Dist. 8) | Courriel (`jesse@jesseforindy.com`, `rongibson.indy@gmail.com`) | Suivi direct avec Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (04 h 41 EST) |
| 2026-12-25 | **Association des anciens membres du Congrès (FMC)** (P. Weichlein, S. Schleidt, L. Harbison, P. Egenhofer, T. Baker, N. Kondo, E. Ardagna) | Courriel (`usafmc.org`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (05 h 00 EST)
| 2026-12-25 | **Collège judiciaire national (The National Judicial College — NJC)** (J. Lyngar, E. O'Brien, M. Burdick, E. Morgan-Beesley, A. Brandt, Info/Registraire) | Courriel (`judges.org` + `sesnyder@q.com`) | Pôle officiel HBEPA, DOI Zenodo (`24278485`), dépôt GitHub, pétition Change.org | Envoyé (05 h 20 EST) ; réponses automatiques enregistrées (retour 28 déc. / 4 janv.) |


---

## Citation Académique Normalisée

> Adamina, A. R. (2026). *Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Cadre Politique Proposé et Architecture Technique de Référence* (Version 7.0). Zenodo. https://zenodo.org/records/24278485
