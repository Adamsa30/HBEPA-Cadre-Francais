# Cahier des Charges Technique (SOW) : Plans d'Architecture de Haut Niveau

**Titre du projet :** Modélisation architecturale et conception de diagrammes de flux pour le cadre d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)  
**Architecte principale :** Anna Rashae Adamina  
**Objectif du projet :** Traduire un manuel conceptuel de politique d'emploi et de handicap de 65 pages en diagrammes d'architecture cloud structurés et en cartographies de vérification technique prêts pour l'évaluation institutionnelle.  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

> **Note importante à l'attention du spécialiste :** Ce projet requiert **uniquement une conception technique de haut niveau et des plans d'architecture**. Aucun code d'environnement de production ni aucun développement logiciel n'est demandé au cours de cette phase de conception.

---

## 1. Contexte du Projet

Le cadre HBEPA est un modèle novateur de politique d'emploi et de handicap conçu pour maintenir l'effectif professionnel et l'identité au travail d'un salarié au moyen de portes de validation à distance. Contrairement aux postes de télétravail classiques, le modèle HBEPA dispense totalement le participant des tâches de production fondées sur des indicateurs de rendement. La présence au travail est plutôt vérifiée exclusivement au moyen d'une authentification réseau et de journaux électroniques de persistance de session, conformément aux normes de suivi du temps de travail (telles que le *Fair Labor Standards Act* — FLSA).

Afin d'être évalué par des cliniques juridiques universitaires et des laboratoires de ressources humaines d'entreprise, ce concept doit être modélisé sous la forme d'un système d'entreprise hautement sécurisé et vérifiable.

---

## 2. Livrables Requis

Le spécialiste sélectionné devra produire trois composantes architecturales distinctes, détaillées ci-dessous :

### Livrable 1 : Diagramme de Flux d'Authentification Entrante et de Jeton OIDC
Un diagramme de séquence détaillé cartographiant l'échange de validation d'identité depuis le navigateur du participant jusqu'aux moteurs d'audit en arrière-plan :
* **Séquence d'authentification :** Séquence de connexion de l'utilisateur via un tunnel de réseau privé virtuel (VPN) d'entreprise sécurisé.
* **Entrée MFA :** Points de contrôle d'intégration pour l'authentification secondaire, incluant les jetons d'authentification multifacteurs (MFA) ou les clés de sécurité matérielles.
* **Cartographie des jetons OIDC :** Conception d'une charge utile (*payload*) de jeton d'identité OpenID Connect (OIDC) utilisant un schéma de signature `RS256`/`ES256`, démontrant comment des revendications (*claims*) personnalisées et restreintes sont transmises aux couches de routage applicatif en aval.

### Livrable 2 : Carte de Ségrégation Logique des Systèmes et des Frontières de Données
Un diagramme d'environnement logique illustrant la séparation technique complète entre les plateformes de santé de l'entreprise et l'infrastructure opérationnelle de base :
* **Isolation médicale :** Un compartiment de données entièrement isolé, accessible exclusivement aux référents santé au travail habilités.
* **Courtier de chaînes binaires (*Binary String Broker*) :** Un pipeline intergiciel restreint qui convertit les dossiers diagnostiques complets en une balise binaire épurée (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`) transmise aux responsables RH.
* **Flux de paie limité à la seule présence :** Un flux de travail sécurisé transmettant uniquement les intervalles horaires vérifiés et les codes dédiés de suivi du temps (*Temps d'aménagement approuvé pour la préservation de l'emploi*) aux modules standard de paie de l'entreprise.

### Livrable 3 : Règles Logiques Automatisées pour les Discordances de Session
Un organigramme de validation cartographiant la manière dont le système traite automatiquement les écarts comportementaux du réseau sans recourir à une surveillance intrusive de la localisation ni à un contrôle biométrique :
* **Règles de détection d'anomalies :** Règles définissant comment le système signale un événement de pointage d'arrivée survenant sans connexion simultanée via un jeton VPN d'entreprise.
* **Routage de la piste d'audit :** Flux acheminant toute connexion anormale vers une file persistante et immuable d'alertes de sécurité en vue d'une résolution administrative menée par un humain.

---

## 3. Qualifications du Spécialiste

Le spécialiste doit justifier d'une expertise avérée dans les domaines techniques suivants :
* **Architecture logicielle d'entreprise :** Expérience confirmée dans la production de plans système professionnels, de diagrammes de flux de données (DFD) et d'organigrammes UML.
* **Gestion des identités et des accès (IAM) :** Maîtrise approfondie d'OAuth 2.0, des spécifications principales d'OpenID Connect et des directives d'identité numérique NIST SP 800-63.
* **DevSecOps et sécurité des données :** Expérience dans la conception de frontières strictes de données cloud, de matrices d'isolation réseau et de journaux d'audit immuables (politiques de stockage WORM).

---

## 4. Calendrier et Budget du Projet

* **Type de mission :** Projet de conception à périmètre fixe ou consultation horaire de courte durée.
* **Délai de livraison :** Remise de l'ensemble des diagrammes d'architecture dans un délai de **5 à 7 jours ouvrés** à compter du lancement du projet.
