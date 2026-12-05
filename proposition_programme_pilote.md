# Proposition de Programme Pilote — Cadre HBEPA

**Référence du document :** `HBEPA-PLT-07` | **Statut :** Cadre opérationnel d'expérimentation et de mise en œuvre  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Intention Exécutive et Objectif du Cadre

Ce document établit la conception stratégique d'un programme pilote contrôlé de 12 mois en entreprise mettant en œuvre l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Ce programme pilote fournit aux laboratoires d'innovation en ressources humaines, aux cliniques juridiques universitaires et aux chercheurs sur le travail un cadre empirique permettant de tester la journalisation à distance fondée uniquement sur la présence, sans indicateurs de performance opérationnelle. En isolant un échantillon restreint et ciblé de candidats dans un environnement de test cloisonné, les entreprises participantes peuvent mesurer la stabilité du système, suivre la conformité en matière de sécurité et isoler les impacts organisationnels dans un cadre maîtrisé.

---

## 2. Feuille de Route Opérationnelle par Phases

Le programme pilote se déploie selon un cycle de vie structuré en quatre étapes, conçu pour intégrer, suivre, évaluer et accompagner la transition des participants en toute sécurité, sans introduire de risques systémiques dans les environnements de production principaux :

### Phase I : Initialisation et Contrôle d'Accès (Mois 1–2)
* Sécuriser l'environnement de test autonome de l'entreprise (*sandbox*) afin d'isoler les bases de données de gestion des temps.
* Intégrer des médecins du travail indépendants chargés de superviser la séquence de la Porte de Validation Médicale.
* Établir les protocoles de sélection des candidats croisant les limitations fonctionnelles cliniques vérifiées et les justificatifs liés au transport.

### Phase II : Déploiement et Authentification Active (Mois 3–8)
* Activer les paramètres sécurisés d'authentification multifacteurs (MFA) et les tunnels VPN individuels pour les comptes approuvés.
* Déployer la journalisation quotidienne de présence, convertissant directement les métadonnées de persistance réseau en plages de pointage.
* Appliquer des frontières strictes de ségrégation médicale, protégeant les responsables hiérarchiques opérationnels contre tout accès aux données cliniques.

### Phase III : Contrôles de Validation du Cycle de Vie (Mois 9–10)
* Exécuter des rapprochements normalisés des données aux intervalles structurels fixes de 30, 60 et 90 jours.
* Suivre les anomalies de discordance générées par le système au moyen d'enquêtes menées par des responsables humains afin de vérifier l'intégrité des configurations.
* Auditer les tendances de rectification des relevés de temps pour garantir la conformité des saisies et prévenir toute modification rétroactive des fichiers.

### Phase IV : Analyse de Transition et Clôture (Mois 11–12)
* Traiter le retour des candidats vers leurs tâches professionnelles habituelles ou engager le parcours normalisé de renouvellement clinique.
* Exporter des journaux de présence anonymisés vers les partenaires de recherche universitaire pour une analyse statistique de viabilité.
* Compiler les indicateurs finaux de maîtrise des risques en vue des décisions de déploiement à plus grande échelle par la direction générale.

---

## 3. Indicateurs du Programme Pilote et Indicateurs Clés de Performance (KPI)

Afin de répondre aux normes d'audit réglementaire et d'étayer la recherche universitaire sur les politiques publiques, le système suit des indicateurs précis répartis sur quatre domaines opérationnels :

| Domaine de performance | Indicateur clé cible (KPI) | Source de vérification et de suivi |
| :--- | :--- | :--- |
| **Intégrité de la sécurité et de l'identité** | Zéro jeton partagé ; correspondance de 100 % entre MFA et horodatages. | Journaux serveur du fournisseur d'identité (IdP) |
| **Séparation des frontières de données** | 0 % de fuite des antécédents médicaux vers la paie ou les supérieurs hiérarchiques. | Journaux de contrôle d'accès et audits de sécurité inter-silos |
| **Pointage et alignement réglementaire (FLSA)** | Corrélation de 100 % entre les sessions VPN et les intervalles enregistrés. | Enregistrements de métadonnées de rapprochement des pointages |
| **Capacité de rétention du programme** | Réduction des ruptures involontaires du contrat de travail liées aux obstacles de suivi. | Registres RH des sorties et intégrations |

---

## 4. Contrôles Intégrés d'Atténuation des Risques du Programme

Afin de garantir des limites d'expérimentation sûres et de prévenir toute responsabilité juridique de l'entreprise, la proposition intègre des mécanismes stricts de sauvegarde opérationnelle :

* **Limitation du périmètre :** Le déploiement initial du programme pilote est strictement limité à un maximum de 1 % de l'effectif total de l'entreprise ou à une division pilote désignée.
* **Suspension automatisée des sessions :** Le statut actif du programme est systématiquement mis en pause si une interruption de validation de jeton ou une erreur d'authentification demeure non résolue pendant plus de 48 heures consécutives.
* **Dérogations manuelles obligatoires :** Toutes les modifications critiques d'admissibilité et d'état de sécurité requièrent une autorisation humaine à double signature, neutralisant tout risque de changement automatisé du statut d'emploi.
