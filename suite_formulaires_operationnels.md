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
  * *Vérifications d'audit :* Accès en lecture seule aux relevés fourni (`Section 3.9(1)`) ; journaux IdP/MFA et tunnels VPN recoupés ; règles d'heures supplémentaires vérifiées.
  * *Décision :* `[ ] Approuvé intégralement` | `[ ] Approuvé avec modification` | `[ ] Refusé (Explication écrite fournie)` | Total heures nettes ajustées (`HBEPA-PRES`) | Identifiant du journal immuable et lot de paie `#`.
  * *Signatures :* Administrateur sécurité réseau | Directeur conformité RH | Spécialiste paie | Accusé de réception de l'explication écrite par le participant.

---

## Formulaire `HBEPA-404` : Validation Médicale et Certification Clinique Minimale

* **Directive de confidentialité :** Strictement isolé au sein de la santé au travail ; ne jamais joindre de dossiers médicaux complets, de diagnostics sans rapport ni d'antécédents familiaux ; ne jamais transmettre aux supérieurs hiérarchiques ni à la paie.
* **Section 1 — Autorisation limitée du demandeur :** Nom du demandeur | Matricule / Date de naissance | Type de demande (`[ ] Évaluation initiale` | `[ ] Recertification 30/60/90 jours` | `[ ] Changement substantiel`) | Signature de consentement limité et date.
* **Section 2 — Certification minimale du professionnel de santé :**
  1. *Affection admissible :* Affection physique, psychique ou neurologique limitant substantiellement les tâches habituelles de production ou les trajets domicile-travail (`[ ] Oui` | `[ ] Non` | `[ ] Impossible à déterminer`).
  2. *Domaines de limitation fonctionnelle :* `[ ] Exécution des tâches assignées` (incapacité d'accomplir les tâches ordinaires soumises à quotas) | `[ ] Obstacle de transport / déplacement` (incapacité médicale de conduire en sécurité ou d'emprunter les transports classiques) | `[ ] Capacité de présence à distance` (aptitude clinique à maintenir une connexion électronique planifiée depuis le domicile).
  3. *Description fonctionnelle synthétique et durée prévisible :* Restrictions professionnelles/de déplacement uniquement ; `[ ] Temporaire (___ jours)` | `[ ] Long terme / Continu` | `[ ] Indéterminée (Réexamen périodique)`.
* **Section 3 — Attestation du professionnel de santé agréé :** Nom et titres du clinicien (`MD, DO, NP, PA, PhD, LCSW`) | Spécialité et numéro d'inscription | Établissement et téléphone | Signature et date.
* **Sections 4 à 6 — Vérification optionnelle d'éducation à la conduite, routage binaire et journal de confidentialité :**
  * *Vérification complémentaire :* Relevé d'études secondaires examiné (`[ ] Aucune formation conduite` | `[ ] Suivie` | `[ ] Dispensé / Sans objet`) ; Permis de conduire / mobilité (`[ ] Vérifié` | `[ ] Non applicable`).
  * *Décision binaire limitée transmise aux RH :* `[ ] ADMISSIBLE` | `[ ] INFORMATIONS SUPPLÉMENTAIRES REQUISES` | `[ ] NON ADMISSIBLE` | Période de validation approuvée et intervalle de contrôle (`30/60/90 jours`) | Restrictions opérationnelles non diagnostiques uniquement.
  * *Exécution et journal de coffre-fort :* Signature du Référent santé au travail et date | Identifiant du coffre-fort isolé et horodatage de transmission.

---

## Formulaire `HBEPA-505` : Addenda de Compétence Juridictionnelle et de Conformité Étatique

* **Section 1 — Accord de référence et désignation de la juridiction :** Nom de l'employeur | Nom du participant | Réf. accord `HBEPA-101` | État/Comté principal de travail à domicile | Choix de la voie (`[ ] Voie A : État de l'Indiana` | `[ ] Voie B : Autre juridiction américaine`).
* **Section 2 — Voie A : Dispositions statutaires spécifiques à l'État de l'Indiana :**
  1. *Paiement et réclamations de salaires (`Ind. Code § 22-2-5` et `§ 22-2-9`) :* Rémunération `HBEPA-PRES` versée aux échéances habituelles de paie ; régularisations `Formulaire HBEPA-303` versées au plus tard lors de la paie suivante.
  2. *Salaire minimum et heures supplémentaires (`Ind. Code § 22-2-2`) :* Rémunération au moins égale au salaire minimum fédéral ou de l'Indiana (`Ind. Code § 22-2-2-4`), avec heures supplémentaires non exemptées préautorisées majorées à `1,5x` au-delà de 40 h/semaine.
  3. *Droits civils (`Ind. Code § 22-9-1`) :* S'applique sans renonciation aux droits prévus par l'*Indiana Civil Rights Law* ou aux obligations d'aménagement interactif de l'ADA.
  4. *Préservation de l'emploi à volonté et règle de non-rupture :* Préserve le régime *at-will* de l'Indiana tout en engageant contractuellement l'employeur à tenir un réexamen interactif humain (`Formulaire HBEPA-202`) avant toute rupture à l'expiration d'un bloc.
  5. *Compétence territoriale et droit applicable :* Régi par le droit de l'État de l'Indiana ; compétence exclusive des tribunaux étatiques ou fédéraux desservant le comté de `[Nom du comté], Indiana`.
* **Section 3 — Voie B : Clause d'adaptation multi-États :** État et comté compétents | Loi applicable sur le salaire minimum et les heures supplémentaires | Loi sur le handicap et l'équité en emploi | Règles de paie finale, pauses et remboursement de frais à distance.
* **Sections 4 et 5 — Fiscalité, accidents du travail, protection des données et signatures :** Retenues fiscales selon l'adresse vérifiée du domicile ; espace de travail à domicile reconnu uniquement pour la présence électronique planifiée au regard des règles d'accidents du travail ; protection au titre des lois étatiques sur la violation de données (`Ind. Code § 24-4.9` le cas échéant) ; signé par le Participant et le Directeur de la conformité RH.
