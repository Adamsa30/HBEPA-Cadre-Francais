# Formulaire Législatif et Parlementaire de Création de Loi

**Projet de Loi Modèle et Proposition d'Étude Statutaire : Loi sur l'Aménagement pour la Préservation de l'Emploi à Domicile (Loi HBEPA)**  
**Intitulé du projet de loi :** Loi visant à instituer une étude parlementaire, un programme pilote volontaire en entreprise et un cadre statutaire pour l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)

| Champ | Saisie |
| :--- | :--- |
| **Auteure principale / Architecte** | Anna Rashae Adamina (Avon, Indiana, États-Unis) |
| **Parrain législatif** | `[Nom du membre du Congrès / Parlementaire]` |
| **Juridiction cible** | Congrès des États-Unis / État de l'Indiana / International |
| **Numéro de projet / résolution** | `[H.R. / S. ______ — En attente d'attribution]` |
| **Série DOI Zenodo** | [`10.5281/zenodo.24776986`](https://doi.org) (`v7.0`) • Concept : `24218017` • Édition française : [`10.5281/zenodo.24848159`](https://zenodo.org) |
| **Dépôt libre d'accès** | [https://github.com](https://github.com) |

> **Recherches publiées, normes cryptographiques et registre institutionnel :** Ce formulaire législatif intègre le cadre politique et l'architecture technique de référence HBEPA accessibles aux pairs (Zenodo v6.0 `10.5281/zenodo.24278485` ; v7.0 `10.5281/zenodo.24776986`), le code source ouvert (`Adamsa30/HBEPA-Framework` et `Adamsa30/HBEPA-Cadre-Francais`), les normes d'assurance d'identité NIST SP 800-63 (AAL2), ainsi que les dépôts politiques officiels archivés auprès d'organismes étatiques, nationaux et internationaux des droits des personnes handicapées (notamment *Indiana Disability Rights*, l'*Indiana Governor's Council for People with Disabilities*, l'administration du comté de Hendricks et la Commission irlandaise des droits de l'homme et de l'égalité).

---

## PARTIE I : CONSTATS LÉGISLATIFS ET DÉCLARATION D'OBJET

### Article 1. Titre abrégé
La présente loi peut être citée sous le titre de **« Loi sur l'Aménagement pour la Préservation de l'Emploi à Domicile »** ou **« Loi HBEPA »**.

### Article 2. Constats législatifs
Le législateur constate et déclare ce qui suit :
* Les lois fédérales existantes sur les aménagements liés au handicap, notamment l'*Americans with Disabilities Act* (ADA), visent principalement à adapter la manière dont un salarié exécute les tâches essentielles de production d'un poste classique.
* Les personnes confrontées à des affections chroniques ou épisodiques sévères, à des contraintes neurodéveloppementales complexes liées à l'exécution des tâches ou à des déficits systémiques de transport subissent fréquemment une rupture contrainte de leur emploi lorsque les rendements habituels deviennent temporairement ou durablement inaccessibles, alors même que la préservation d'une identité professionnelle active constitue un objectif distinct de maintien dans l'emploi.
* Une classification transparente, vérifiable et juridiquement encadrée de préservation de l'emploi — dissociant la continuité professionnelle des indicateurs immédiats de production — offre une alternative contrôlable au licenciement sans jamais présenter des heures d'aménagement non productives comme du travail productif.

### Article 3. Objet
La présente loi a pour objet d'autoriser une étude parlementaire officielle, d'instaurer un programme pilote volontaire en entreprise d'une durée de 12 mois et de codifier les garde-fous statutaires applicables à l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA).

*IL EST DÉCRÉTÉ PAR LE SÉNAT ET LA CHAMBRE DES REPRÉSENTANTS DES ÉTATS-UNIS D'AMÉRIQUE RÉUNIS EN CONGRÈS :*

---

## PARTIE II : DÉFINITIONS STATUTAIRES ET ARCHITECTURE DE CONTRÔLE EN TROIS PORTES

### Article 4. Définitions
Aux fins de la présente loi :
* **« Temps d'aménagement approuvé pour la préservation de l'emploi »** désigne les heures planifiées et authentifiées de présence réseau à distance enregistrées par un participant approuvé qui est officiellement dispensé des tâches ordinaires de production.
* **« Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) »** désigne un dispositif volontaire et officiellement autorisé permettant à un salarié admissible de demeurer employé depuis son domicile, d'enregistrer électroniquement ses horodatages d'arrivée et de départ au moyen de sessions authentifiées et de maintenir la continuité de son emploi sans indicateurs assignés de production.
* **« Employeur participant »** désigne tout employeur ou établissement d'enseignement supérieur qui choisit volontairement d'adopter une politique HBEPA ou de participer à un programme pilote autorisé.

### Article 5. Admissibilité des candidats et contrôle opérationnel en trois portes
La participation requiert la validation successive de trois portes administratives séquentielles :
* **Porte 1 — Pare-feu opérationnel de données et validation médicale :** La documentation clinique est transmise de manière confidentielle à un Référent Santé au Travail selon le principe d'information minimale, acheminant uniquement des balises binaires restreintes (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`) vers l'administration RH. *(Les critères complémentaires de vérification prévus dans l'architecture de référence, tels que l'attestation de l'absence de formation officielle à la conduite au moyen des relevés scolaires, font l'objet d'un examen juridique de conformité statutaire.)*
* **Porte 2 — Autorisation de l'aménagement et dispense de production :** Approbation écrite de l'employeur définissant l'horaire à distance, le fuseau horaire, la période fixe d'évaluation (cycle de `30`, `60` ou `90 jours`), l'exemption explicite des quotas de production fondés sur des indicateurs, la structure de rémunération et le maintien des avantages sociaux.
* **Porte 3 — Sécurité cryptographique réseau et suivi du temps :** Déploiement de jetons d'authentification multifacteurs (MFA) conformes aux normes NIST SP 800-63 (niveau d'assurance élevé AAL2), persistance chiffrée des sessions VPN d'entreprise et journaux d'audit immuables associant les horodatages aux relevés dédiés d'aménagement.

---

## PARTIE III : GARDE-FOUS OPÉRATIONNELS, ALIGNEMENT FLSA ET PROTECTIONS

### Article 6. Qualification au titre du temps de travail (FLSA) et intégrité des déclarations
* La persistance validée d'une session réseau à distance dans le cadre d'un horaire HBEPA approuvé est classée en toute transparence dans les systèmes de paie comme *Temps d'aménagement approuvé pour la préservation de l'emploi* et ne peut jamais être falsifiée ni certifiée comme rendement productif.
* Les taux de rémunération, les règles relatives aux heures supplémentaires ainsi que le maintien de la couverture santé, de l'ancienneté et des droits à la retraite sont expressément fixés par écrit avant toute activation.

### Article 7. Ségrégation des données et protections contre la surveillance intrusive
* Les dossiers médicaux demeurent strictement isolés au sein des systèmes de santé au travail ; les supérieurs hiérarchiques ordinaires et les bases de paie reçoivent exclusivement les balises binaires d'admissibilité et les heures de présence vérifiées.
* Les journaux d'authentification réseau vérifient uniquement l'intégrité de la session et ne peuvent être utilisés pour imposer un suivi continu de localisation physique ou une vidéosurveillance aux participants.

### Article 8. Cycles fixes de réexamen et garde-fou contre le licenciement
Les aménagements s'appliquent par périodes fixes d'évaluation de **30, 60 ou 90 jours**. L'expiration ou l'achèvement d'une période HBEPA n'entraîne jamais un licenciement automatique ; l'employeur doit préalablement engager un dialogue interactif afin d'examiner d'autres aménagements possibles.

---

## PARTIE IV : ÉTUDE PARLEMENTAIRE, PROGRAMME PILOTE ET ENTRÉE EN VIGUEUR

### Article 9. Étude parlementaire et programme pilote volontaire de 12 mois
* **Étude parlementaire :** Dans un délai de 180 jours suivant la promulgation, le Secrétaire au Travail, en concertation avec des chercheurs spécialisés dans les droits des personnes handicapées et le travail, remet au Congrès un rapport évaluant la compatibilité avec l'ADA, l'indemnisation fondée sur la présence au regard du FLSA, l'articulation avec les législations étatiques sur les salaires et les contrôles anti-fraude.
* **Programme pilote volontaire et évaluation fiscale :** Le Département du Travail est habilité à superviser un programme pilote volontaire en entreprise d'une durée de 12 mois et à évaluer des mécanismes de crédits d'impôt compensatoires pour les employeurs participants.

### Article 10. Entrée en vigueur
La présente loi entre en vigueur le `[Insérer la date d'entrée en vigueur, par ex. 1er janvier 2028]`.

---

## PARTIE V : BLOC DE SOUMISSION LÉGISLATIVE ET D'ENREGISTREMENT DU PARRAIN

| Champ de soumission | Saisie |
| :--- | :--- |
| **Soumis par** | Anna Rashae Adamina (Avon, Indiana) |
| **Date de soumission** | `[JJ/MM/AAAA]` |
| **Renvoi en commission** | `[ ]` Commission de l'Éducation et du Travail (Chambre) \| `[ ]` Commission HELP (Sénat) \| `[ ]` Assemblée générale de l'Indiana / Commission étatique |
| **Action demandée** | `[ ]` Résolution d'étude parlementaire \| `[ ]` Dépôt officiel de projet de loi \| `[ ]` Projet pilote clinique juridique / laboratoire RH |
| **Signature de l'auteure et architecte principale** | `[Signature]` |
| **Signature du parlementaire parrain / président de commission** | `[Signature]` |
