# Formulaire d'Autorisation d'Isolation des Données Médicales (HIPAA)

**Infrastructure de Référence du Modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**  
**Type de document :** Annexe de portefeuille / Modèle d'autorisation de confidentialité clinique  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

> **Note pédagogique et contexte politique :** Ce document constitue un modèle politique conceptuel destiné aux laboratoires de recherche universitaire, juridique et RH évaluant la conformité dans le cadre proposé de l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Il établit des frontières strictes de données afin de séparer les informations médicales des réseaux de gestion de l'entreprise.

La présente autorisation est conforme aux dispositions de la règle de confidentialité HIPAA (45 C.F.R. Parties 160 et 164). Elle autorise l'entité communicante désignée ci-dessous à transmettre uniquement les informations de santé protégées (PHI) strictement nécessaires à un module indépendant et isolé de validation médicale, tout en liant juridiquement l'employeur à un accès limité à un statut administratif distinct et hautement restreint.

---

## 1. Identification du Patient / Salarié

| Champ | Saisie |
| :--- | :--- |
| **Nom du salarié** | `[Nom complet du salarié]` |
| **Date de naissance** | `[JJ/MM/AAAA]` |
| **Nom de l'employeur** | `[Nom de l'employeur participant]` |

---

## 2. Entité Communicante Autorisée

J'autorise par la présente le réseau de soins médicaux traitant ci-dessous à communiquer mes justificatifs médicaux et scolaires strictement nécessaires à l'examen de mon admissibilité :

* `[ ]` **Indiana University Health (IU Health)** — Systèmes cliniques intégrés
* `[ ]` **Autre réseau de soins précisé :** `[Préciser l'établissement médical / réseau de soins]`

---

## 3. Frontières Architecturales Strictes des Données et Isolation du Destinataire

Par la signature du présent document, la personne concernée autorise la communication exclusivement au module isolé du **Référent Santé au Travail** (*Occupational Health Liaison*). Conformément aux principes techniques fondamentaux de l'architecture de référence HBEPA, les frontières de données suivantes sont juridiquement et opérationnellement obligatoires :

* `[ ]` **Ségrégation médicale stricte :** L'ensemble des dossiers bruts de validation clinique ainsi que les profils historiques scolaires et de transport demeurent intégralement confinés au sein des environnements logiques de la couche de validation de santé au travail.
* `[ ]` **Routage binaire sortant :** Le canal de communication sortant reliant la couche de validation médicale à l'unité de conformité RH de l'entreprise est limité exclusivement à une chaîne binaire unique : `'Admissible'` (*Eligible*), `'Informations supplémentaires requises'` (*Additional Information Required*) ou `'Non admissible'` (*Not Eligible*).
* `[ ]` **Cécité hiérarchique et de la paie :** Les équipes de la paie, les responsables hiérarchiques et les directeurs opérationnels ne disposent d'aucune autorisation d'accès aux diagnostics bruts, aux limitations spécifiques ni aux dossiers cliniques. L'accès du service de la paie est strictement limité aux intervalles horaires de présence validés sous le code de suivi *Temps d'aménagement approuvé pour la préservation de l'emploi*.

---

## 4. Périmètre des Informations Communiquées

Le périmètre de la présente autorisation est strictement limité aux informations minimales nécessaires pour déterminer l'admissibilité structurelle au programme, conformément au manuel des contrôles techniques HBEPA :

* Documentation clinique attestant une affection admissible ou une restriction liée à l'exécution des tâches.
* Limitations fonctionnelles directement pertinentes au regard d'un dispositif de préservation de l'emploi à domicile.
* Relevés scolaires du secondaire confirmant expressément l'absence historique de toute formation à la conduite automobile, validant l'obstacle structurel lié au transport.

---

## 5. Droits de la Personne et Mentions Légales Importantes

* **Révocation :** Je comprends que j'ai le droit de révoquer la présente autorisation par écrit à tout moment, sauf dans la mesure où des mesures ont déjà été prises sur la base de celle-ci. La révocation de cette autorisation suspendra immédiatement la boucle de validation d'admissibilité.
* **Participation volontaire :** Je comprends que la signature de la présente autorisation est volontaire. Le cadre HBEPA constitue un avantage volontaire de rétention en entreprise et un modèle politique expérimental ; le refus de signer empêchera l'évaluation au titre de ce statut spécifique mais n'autorise en aucun cas le licenciement automatique de l'emploi de base sans la tenue des dialogues interactifs habituels d'aménagement.

---

## 6. Signatures et Attestations

| Champ de signature | Saisie |
| :--- | :--- |
| **Signature du salarié / patient ou du représentant légal autorisé** | `[Signature]` |
| **Date** | `[JJ/MM/AAAA]` |
| **Nom en lettres d'imprimerie du représentant et nature du mandat (le cas échéant)** | `[Nom en lettres d'imprimerie et qualité juridique]` |
