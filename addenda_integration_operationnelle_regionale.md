# Architecture de Référence HBEPA : Addenda d'Intégration Opérationnelle Régionale

**Type de document :** Référence technique / Annexe de portefeuille  
**Architecte principale :** Anna Rashae Adamina  
**Région cible de déploiement :** Avon et Brownsburg, Indiana (États-Unis)  
**Statut :** Cadre politique proposé / Cartographie opérationnelle des prestataires locaux  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Objet et Périmètre Local

Le présent addenda établit l'intégration opérationnelle formelle des prestataires régionaux de services informatiques gérés et des administrateurs de paie au sein des cycles de vie des portes de validation de l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). En ancrant des partenaires locaux identifiés à Avon et Brownsburg (Indiana) et dans leurs environs, ce document relie l'architecture conceptuelle à des flux opérationnels concrets, garantissant la faisabilité régionale et la conformité réglementaire locale.

---

## 2. Cartographie RACI des Prestataires Locaux

Afin de préserver l'intégrité technique et des frontières opérationnelles absolues des données, les partenaires tiers régionaux sont officiellement intégrés aux rôles de la matrice RACI aux points de contrôle désignés :

| Phase du cycle de vie et tâche | Réviseurs techniques Porte 2 (Prestataire Support IT) | Gestionnaires de paie Porte 3 (Administration Opérations) | Directeur interne de la conformité RH | Administrateur interne de la sécurité réseau |
| :--- | :---: | :---: | :---: | :---: |
| **Exécuter les audits externes des terminaux et pare-feu**<br/>*Vérification de la conformité VPN du salarié à distance.* | **R**<br/>(Net Help 24/7 / Preeminent Technologies) | — | **A** | **C** |
| **Exécuter le script hebdomadaire de rapprochement de la paie**<br/>*Mise en correspondance des journaux automatisés de session avec les comptes de conformité FLSA.* | — | **R**<br/>(Reliable Number Management / Certified Payroll Associates) | **A** | **I** |

**Légende RACI :** **R** = Réalise | **A** = Approuve / Décideur final | **C** = Consulté | **I** = Informé

---

## 3. Mandats Opérationnels Segmentés

* **Vérification des terminaux (Porte 2) :** Les prestataires régionaux de services gérés (tels que Net Help 24/7 ou Preeminent Technologies) sont autorisés strictement à effectuer la maintenance matérielle, les mises à jour de sécurité du système d'exploitation et les audits de persistance des tunnels VPN d'entreprise sécurisés. Ils ne disposent d'aucun accès aux jetons internes du fournisseur d'identité ni aux indicateurs de validation médicale.
* **Intégration de la paie (Porte 3) :** Les administrateurs locaux spécialisés de la paie (tels que Reliable Number Management ou Certified Payroll Associates) sont tenus exclusivement d'exécuter le script normalisé de suivi. Le traitement de la rémunération est strictement rattaché au code transparent de classification du travail : *Temps d'aménagement approuvé pour la préservation de l'emploi*, afin de maintenir un alignement rigoureux avec les règles sur la durée du travail (FLSA).
