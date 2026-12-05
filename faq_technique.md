# FAQ Technique HBEPA : Identité Réseau et Contrôles d'Intégrité des Présences

**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**  
**Auteure :** Anna Rashae Adamina  
**Objet :** Référentiel opérationnel destiné aux chercheurs universitaires, juristes, professionnels des ressources humaines et décideurs législatifs  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org/records/24848159](https://zenodo.org/records/24848159))

---

## 1. Quel est l'objectif de la couche de sécurité technique ?
Le modèle HBEPA propose que les participants admissibles pointent à l'arrivée et au départ depuis leur domicile au moyen d'un système électronique de suivi du temps contrôlé par l'employeur.

La couche de sécurité vise à établir que **la personne qui enregistre l'événement de présence est un salarié authentifié utilisant une méthode d'accès autorisée.**

Elle **n'établit pas** que le salarié a exécuté des tâches professionnelles habituelles.

---

## 2. Comment l'identité serait-elle validée ?
Le système proposé peut s'appuyer sur des contrôles d'identité d'entreprise standard tels que :

* Identifiant et mot de passe du salarié
* Authentification multifacteurs (MFA)
* Applications d'authentification ou clés de sécurité matérielles
* Appareils gérés par l'employeur
* Certificats d'appareil, le cas échéant
* Authentification et expiration de session

L'objectif est d'associer chaque événement de pointage (arrivée et départ) à un compte salarié vérifié.

---

## 3. Quel rôle joue un VPN d'entreprise ?
Si l'employeur exige un accès VPN, celui-ci fournit une couche supplémentaire de sécurité et de contrôle réseau.

Une connexion réussie génère des journaux indiquant :

> **Compte salarié → session authentifiée → heure de connexion → accès réseau → heure de déconnexion**

Le VPN doit être considéré comme un **contrôle de sécurité et d'authentification**, et non comme une preuve d'exécution d'un travail productif.

---

## 4. Quelles données le système de suivi du temps enregistrerait-il ?
Un événement de pointage HBEPA peut contenir les champs suivants :

| Champ | Objet |
| :--- | :--- |
| **Identifiant salarié** | Identifie le participant |
| **Date** | Établit le jour calendaire |
| **Heure d'arrivée** | Établit le début de la période approuvée |
| **Heure de départ** | Établit la fin de la période approuvée |
| **Événement d'authentification** | Confirme l'accès au compte |
| **Statut d'aménagement** | Identifie le temps HBEPA |
| **Historique des corrections** | Empêche toute modification silencieuse |

---

## 5. Comment le système pourrait-il détecter les anomalies ou fraudes de présence ?
Le système compare des journaux indépendants à travers quatre couches :

```text
Fournisseur d'identité (IdP)
            ↓
Authentification VPN / Réseau
            ↓
Système de gestion des temps
            ↓
Registre de paie
```

Une discordance inexpliquée — par exemple, un événement de pointage sans événement d'authentification correspondant — génère un **indicateur d'audit pour examen humain**.

Un indicateur ne constitue pas automatiquement un constat de fraude.

---

## 6. Les journaux VPN prouvent-ils que le salarié se trouvait physiquement à son domicile ?
**Non.**

Les journaux VPN et d'identité permettent d'établir qu'un compte authentifié s'est connecté aux systèmes de l'employeur. Ils ne doivent généralement pas être présentés comme une preuve définitive de la localisation physique d'un salarié.

Le modèle HBEPA n'exige donc pas de géolocalisation continue et intrusive pour valider la présence.

---

## 7. Ces journaux prouvent-ils que le salarié a accompli un travail ?
**Non.**

Cette distinction est fondamentale dans le cadre HBEPA. L'aménagement proposé prévoit expressément des périodes durant lesquelles le participant est **dispensé des tâches de production habituelles**.

Par conséquent :
* **Preuve d'authentification = preuve de présence / pointage autorisé.**
* **Preuve d'authentification ≠ preuve de travail productif.**

---

## 8. Comment les enregistrements seraient-ils protégés ?
Le système proposé repose sur :

* Des contrôles d'accès stricts
* L'authentification multifacteurs
* Le chiffrement des données
* Des journaux d'audit immuables ou inviolables
* Un accès administratif fondé sur les rôles
* Des durées de conservation documentées
* Des procédures de gestion des incidents de sécurité

Les informations médicales doivent demeurer strictement séparées des registres ordinaires de suivi du temps et des journaux réseau.

---

## 9. Que se passe-t-il en cas de divergence entre les enregistrements ?
Toute divergence déclenche un examen documenté. Par exemple :

| Scénario | Action du système |
| :--- | :--- |
| **Pointage présent + session VPN présente** | → Validation normale |
| **Pointage présent + anomalie d'authentification** | → Examen requis |
| **Pointage présent + absence de connexion VPN (lorsqu'elle est obligatoire)** | → Examen requis |
| **Relevé de temps corrigé** | → Correction conservée dans l'historique d'audit |

Le système doit offrir la possibilité de rectifier les erreurs techniques légitimes avant toute décision défavorable.

---

## 10. Quel est le principe technique fondamental ?
**Le cadre HBEPA utilise la technologie pour vérifier l'intégrité des présences — et non pour fabriquer des preuves d'un travail qui n'a pas été exécuté.**

L'objectif de l'architecture de sécurité proposée est d'établir une distinction transparente et vérifiable entre le **temps autorisé de préservation de l'emploi** et le **travail productif ordinaire**.

---

> **Statut de la politique :** Ce document constitue un cadre technique proposé à des fins de recherche et d'examen législatif. Il ne crée pas un droit légal existant et nécessite une analyse approfondie en droit du travail, réglementation du temps de travail, protection des données personnelles, cybersécurité et droits des personnes handicapées avant toute mise en œuvre.
