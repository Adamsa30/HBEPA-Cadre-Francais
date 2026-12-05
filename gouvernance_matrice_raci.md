# Gouvernance du Programme HBEPA : Matrice des Rôles et Responsabilités Opérationnels (Tableau RACI)

**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org/records/24848159](https://zenodo.org/records/24848159))

Cette spécification établit la hiérarchie structurelle et le cadre de responsabilité opérationnelle requis pour administrer l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). En délimitant clairement les frontières entre les différentes portes de validation opérationnelle du modèle, cette matrice fournit aux cliniques juridiques universitaires évaluant la compatibilité légale et aux laboratoires RH d'entreprise vérifiant la conformité à la confidentialité un référentiel vérifiable de gestion du cycle de vie.

---

## Définitions des Attributions RACI

* **Réalisateur (R — *Responsible*) :** Le rôle qui exécute physiquement la tâche ou l'étape de validation du système.
* **Approbateur (A — *Accountable*) :** La personne investie de l'autorité opérationnelle finale, du droit de veto et de la validation structurelle. Un seul **A** est attribué par piste.
* **Consulté (C — *Consulted*) :** Les experts métier dont l'avis ou les recommandations spécifiques sont recueillis avant l'exécution d'une étape clé.
* **Informé (I — *Informed*) :** Les parties prenantes qui reçoivent les notifications d'achèvement ou les alertes techniques sans intervenir dans l'exécution directe.

---

## Tableau de la Matrice de Gouvernance Opérationnelle

| Étape du cycle de vie HBEPA et tâches des portes de validation | Participant (Salarié) | Référent santé au travail | Administrateur sécurité réseau | Directeur de la conformité RH | Service de la paie d'entreprise |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Phase 1 : Porte de validation médicale** | | | | | |
| **1.1** Soumettre les justificatifs médicaux de handicap et les relevés d'éducation à la conduite | R | A | — | — | — |
| **1.2** Évaluer les limitations diagnostiques selon le principe strict d'information minimale | I | R / A | — | C | — |
| **1.3** Transmettre une décision binaire isolée d'admissibilité à l'équipe administrative | I | R / A | — | I | — |
| **Phase 2 : Porte d'autorisation de l'aménagement** | | | | | |
| **2.1** Définir les paramètres horaires, la durée et les fuseaux horaires | C | C | — | R / A | I |
| **2.2** Réaliser une analyse d'impact opérationnel et de viabilité poste par poste | I | — | — | R / A | — |
| **2.3** Autoriser formellement l'activation de la période de rétention avec avantages maintenus | I | I | I | R / A | I |
| **Phase 3 : Porte de sécurité réseau et de suivi du temps** | | | | | |
| **3.1** Déployer les jetons matériels, les autorisations MFA et l'accès VPN d'entreprise sécurisé | I | — | R / A | — | — |
| **3.2** Exécuter le suivi quotidien des sessions de pointage à distance (arrivée et départ) | R | — | I | A | — |
| **3.3** Signaler les anomalies réseau, les discordances de session et les lacunes de journalisation | I | — | R / A | I | — |
| **Phase 4 : Porte de gestion des temps et de la paie** | | | | | |
| **4.1** Traiter les horodatages d'aménagement validés comme temps de suivi indemnisable actif | I | — | — | A | R |
| **4.2** Auditer, traiter et archiver de manière permanente les demandes autorisées de correction de journal | R | — | — | R / A | I |
| **4.3** Arbitrer les litiges salariaux formels ou les écarts inattendus dans la piste d'audit | C | — | C | A | R |
| **Phase 5 : Évaluation, rechute et sortie** | | | | | |
| **5.1** Appliquer les points de contrôle fixes d'évaluation à 30, 60 ou 90 jours | I | C | — | R / A | — |
| **5.2** Exécuter le parcours structurel de retour au statut de base ou activer la réautorisation | C | R | I | A | I |

---

## Contrôles Critiques de Délimitation des Données

Afin de garantir la solidité juridique et opérationnelle, le programme impose trois frontières techniques explicites :

1. **Ségrégation médicale stricte :** Les dossiers médicaux demeurent entièrement isolés au sein du module de santé au travail. Les supérieurs hiérarchiques ordinaires, les équipes de paie et les directeurs opérationnels ne disposent d'aucun accès aux données cliniques diagnostiques détaillées.
2. **Routage de sortie binaire :** Le canal de communication reliant la couche de validation médicale aux paramètres administratifs des ressources humaines est strictement limité à une chaîne binaire : `Admissible` (*Eligible*), `Informations supplémentaires requises` (*Additional Information Required*) ou `Non admissible` (*Not Eligible*).
3. **Données de paie limitées à la seule présence :** Le service de la paie traite la rémunération exclusivement sur la base des relevés de présence vérifiés par le système de pointage et des codes d'aménagement automatisés, maintenant ainsi les bases de données de paie juridiquement hermétiques aux détails relatifs aux limitations fonctionnelles.
