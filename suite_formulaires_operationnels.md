# Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) — Suite Complète des Formulaires Opérationnels (Version 3.0)

**Dossier Complet d'Admission Multi-Portes, de Confidentialité Médicale, d'Audit du Pointage, de Réexamen du Cycle de Vie et de Droit Applicable (`Formulaires HBEPA-101 à HBEPA-505`)**  
**Architecte principale :** Anna Rashae Adamina  
**Publications de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` | `10.5281/zenodo.24777602` | `10.5281/zenodo.24218019`

> **Avis de classification politique et juridique :** La présente suite de formulaires opérationnels met en œuvre l'architecture de référence conceptuelle de l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Ces instruments sont conçus comme des modèles volontaires de maintien dans l'emploi, de recherche clinique juridique et de laboratoires RH. Ils ne créent pas un droit statutaire en vigueur au titre de l'ADA ou du FLSA en l'absence d'adoption formelle par l'employeur ou d'adoption législative, et doivent être examinés par des juristes spécialisés en droit du travail, durée du travail et protection des données avant tout déploiement institutionnel.

---

## Index Principal du Portefeuille et Garde-Fous Fondamentaux

| Code / Réf. | Intitulé du document | Périmètre opérationnel et porte de validation |
| :--- | :--- | :--- |
| **`HBEPA-101`** | Accord d'Aménagement et Formulaire d'Admission | **Exécution globale Portes 1 à 3 :** Modalités volontaires de maintien, paramètres d'horaire, règles de rémunération `HBEPA-PRES`, dispense de production et signatures multipartites. |
| **`HBEPA-202`** | Liste de Contrôle du Cycle de Vie à 30 / 60 / 90 Jours | **Audit périodique et gouvernance de sortie :** Contrôles de conformité technique, viabilité opérationnelle, parcours de recertification et garde-fous humains contre le licenciement. |
| **`HBEPA-303`** | Formulaire de Correction de Pointage et Litige de Paie | **Piste d'audit du temps de travail :** Rectifications immuables d'horodatage, vérification des écarts de session VPN/MFA, attestation d'absence de faux travail et résolution écrite des litiges. |
| **`HBEPA-404`** | Validation Médicale et Certification Clinique | **Examen médical isolé Porte 1 :** Divulgation clinique minimale nécessaire, vérification du relevé d'éducation à la conduite et routage binaire isolé. |
| **`HBEPA-505`** | Addenda de Compétence Juridictionnelle et Droit Applicable | **Clause de conformité statutaire :** Aligne l'accord sur le droit de l'Indiana (Voie A) ou les règles personnalisées multi-États/juridictions (Voie B). |
| **`HBEPA-GOV-01`** | Matrice des Rôles et Responsabilités (Charte RACI) | Définit les rôles Réalise, Approuve, Consulté et Informé sur les cinq phases du cycle de vie et impose des frontières strictes de données. |
| **`HBEPA-TRN-01`** | Guide de Formation en Entreprise | Fournit les instructions quotidiennes de pointage VPN/MFA, les règles d'intégrité déclarative et les normes d'interdiction de surveillance. |

* **Garde-fous obligatoires du dossier :** (1) **Ségrégation médicale stricte** (sortie binaire uniquement : `ADMISSIBLE`, `INFORMATIONS SUPPLÉMENTAIRES REQUISES` ou `NON ADMISSIBLE`) ; (2) **Intégrité absolue des déclarations** (aucune fausse certification de travail ; suivi sous le code `HBEPA-PRES`) ; (3) **Limitation anti-surveillance** (horodatages IdP/MFA/VPN uniquement ; aucune géolocalisation GPS continue ni vidéosurveillance) ; et (4) **Garde-fou contre le licenciement** (l'expiration d'une période ou une anomalie technique de connexion n'entraîne jamais une rupture automatique sans dialogue interactif humain).

---

## Formulaire `HBEPA-101` : Accord d'Aménagement et Formulaire d'Admission

* **Section 1 — Identification de l'employeur et du participant :** Raison sociale de l'employeur | Code département / identifiant employeur | Nom légal complet du participant | Matricule salarié | Intitulé et classification du poste | Lieu de travail à domicile approuvé | Date de la demande.
* **Section 2 — Synthèse de validation Porte 1 (Confidentiel — Santé au travail uniquement) :**
  * *Limitation clinique / fonctionnelle :* Attestation d'un clinicien agréé au dossier (`Formulaire HBEPA-404`) (`[ ] Vérifié` / `[ ] Incomplet`).
  * *Historique de transport / éducation à la conduite :* Relevé d'études secondaires confirmant l'absence de cours d'éducation à la conduite et documentant les obstacles systémiques de transport (`[ ] Vérifié` / `[ ] Dispensé / Sans objet`).
  * *Décision binaire de santé au travail transmise aux RH :* `[ ] ADMISSIBLE` | `[ ] INFORMATIONS SUPPLÉMENTAIRES REQUISES` | `[ ] NON ADMISSIBLE`.
* **Section 3 — Autorisation d'horaire et de rémunération Porte 2 :**
  * *Durée du bloc d'évaluation :* `[ ] 30 jours` | `[ ] 60 jours` | `[ ] 90 jours` | Date d'effet : `[JJ/MM/AAAA]` | Date obligatoire de réexamen : `[JJ/MM/AAAA]`.
  * *Horaire et rémunération :* Jours ouvrés approuvés (`[Lun–Ven]`) | Plage horaire et fuseau (`[Début–Fin, Fuseau]`) | Règles de repas/repos | Code de paie : **`HBEPA-PRES`** (*Temps d'aménagement approuvé pour la préservation de l'emploi*) au taux de `$[Taux]/h` (`$[Taux]/période`), avec maintien de la couverture santé, de l'ancienneté et des droits à la retraite. Heures supplémentaires interdites sauf autorisation écrite préalable.
  * *Dispense de production :* Le participant est officiellement dispensé des tâches ordinaires de production fondées sur des quotas durant ce bloc.
* **Section 4 — Identité réseau et contrôles anti-fraude Porte 3 :** Authentification VPN d'entreprise + IdP/MFA requise au début et à la fin de poste ; les horodatages attestent uniquement la présence (aucune fausse certification de travail) ; surveillance continue GPS/webcam interdite ; piste d'audit immuable avec examen humain des écarts.
* **Section 5 — Réexamen interactif et garde-fou contre la rupture :** Accord volontaire de maintien dans l'emploi ; l'expiration ou la fin d'un bloc déclenche obligatoirement un processus interactif documenté (`Formulaire HBEPA-202`) avant toute rupture.
* **Section 6 — Signatures multipartites :** Signature du participant et date | Directeur de la conformité RH (Porte 2) | Référent santé au travail (Statut binaire Porte 1 uniquement) | Administrateur sécurité réseau et paie (Déploiement Porte 3).

---

## Formulaire `HBEPA-202` : Liste de Contrôle du Cycle de Vie à 30 / 60 / 90 Jours

* **Section 1 — Identification du point de contrôle :** Nom du participant | Matricule et réf. accord `#` | Date de début du bloc actif | Date prévue du contrôle | Étape (`[ ] Contrôle 30 jours` | `[ ] Contrôle 60 jours` | `[ ] Porte 90 jours`).
* **Section 2 — Contrôle à 30 jours (Conformité technique et intégrité du pointage) :**
  * *Persistance VPN et MFA :* Concordance des journaux d'authentification IdP avec les horodatages d'arrivée et de départ (`[ ] Conforme` / `[ ] Réexamen requis`).
  * *Codification paie :* Heures enregistrées exclusivement sous `HBEPA-PRES` sans fausse certification de travail et avec ségrégation médicale totale (`[ ] Conforme` / `[ ] Correction journalisée`).
  * *Résolution des anomalies :* Écarts techniques examinés de manière bienveillante avant toute mesure défavorable (`[ ] Aucun / Résolu` / `[ ] Enquête ouverte`).
* **Section 3 — Contrôle à 60 jours (Engagement et viabilité opérationnelle) :**
  * *Régularité des horaires :* Respect régulier des plages approuvées et des procédures de signalement d'absence (`[ ] Régulier` / `[ ] Écart constaté`).
  * *Impact opérationnel :* Fonctionnement sans perturbation majeure pour les équipes interconnectées (`[ ] Viable` / `[ ] Ajustement nécessaire`).
  * *Audit de confidentialité :* Absence de fuite de données médicales et absence de surveillance GPS/webcam intrusive (`[ ] Conforme` / `[ ] Alerte d'audit`).
* **Section 4 — Porte à 90 jours (Parcours de transition) :**
  * `[ ] Parcours A — Retour aux fonctions habituelles :` Obstacles résolus ; reprise des tâches ordinaires et désactivation du code `HBEPA-PRES`.
  * `[ ] Parcours B — Réautorisation du bloc :` Obstacles persistants ; la santé au travail procède à une recertification minimale nécessaire (`Formulaire HBEPA-404`) pour un nouveau bloc de 30/60/90 jours.
  * `[ ] Parcours C — Aménagement alternatif :` Structure HBEPA non viable pour le poste ; ouverture d'un dialogue interactif documenté (ADA) pour évaluer un poste adapté, un reclassement ou un congé.
  * `[ ] Parcours D — Sortie volontaire du participant :` Demande formelle de fin du dispositif HBEPA ou démission volontaire du participant.
* **Sections 5 et 6 — Attestation de non-licenciement et signatures :** Résumé non diagnostique du dialogue ; le Directeur de la conformité RH certifie que l'issue du bloc n'a entraîné aucun licenciement automatique ; signé par le Directeur conformité RH, le Référent santé au travail, l'Administrateur sécurité réseau et le Participant.

---

## Formulaire `HBEPA-303` : Demande de Correction de Pointage et Litige de Paie

* **Section 1 — Identification de la demande :** Nom du participant | Matricule | Période de paie concernée | Date et fuseau de soumission | Catégorie (`[ ] Oubli pointage arrivée/départ` | `[ ] Examen écart session VPN/MFA` | `[ ] Litige taux horaire / heures supplémentaires`).
* **Section 2 — Calendrier des événements et corrections :** Tableau consignant `Date` | `Événement système enregistré` | `Heure réelle demandée` | `Code temps (HBEPA-PRES)` | `Motif / Anomalie technique` (les événements d'origine demeurent conservés dans le journal d'audit immuable).
* **Section 3 — Explication du litige et attestation d'absence de faux travail :** Exposé de l'écart ; le participant certifie que les heures demandées reflètent sa présence authentifiée à distance durant les plages approuvées et ne revendiquent aucune production non accomplie.
* **Sections 4 à 6 — Audit administratif, décision et signatures :**
