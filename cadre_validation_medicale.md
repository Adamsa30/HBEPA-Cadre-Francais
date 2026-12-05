# Cadre de Validation Médicale et d'Admissibilité — HBEPA

**Référence du document :** `HBEPA-MED-02` | **Statut :** Composante centrale du cadre politique  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org/records/24848159](https://zenodo.org/records/24848159))

---

## 1. Objet et Portée Stratégique

Ce cadre établit les protocoles opérationnels de la **Porte 1 : La Porte de Validation Médicale** du modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). L'architecture de validation est conçue pour fournir aux cliniques juridiques universitaires examinant la compatibilité légale (telle que l'*Americans with Disabilities Act* — ADA et les cadres de non-discrimination) ainsi qu'aux laboratoires RH d'entreprise évaluant les infrastructures de confidentialité un protocole fiable et juridiquement défendable. Il définit des critères objectifs d'admissibilité des candidats tout en imposant un pare-feu absolu sur les données de santé protégées.

---

## 2. Critères d'Admissibilité des Candidats

Pour satisfaire aux conditions d'admission au dispositif, les candidats doivent fournir des justificatifs vérifiables répondant à deux critères distincts de validation :

* **Critère 1 — Handicap et limitations fonctionnelles :** Présentation de dossiers médicaux officiels établis par un praticien agréé attestant d'obstacles fonctionnels sévères liés à l'exécution des tâches ou de limitations cognitives ou physiques importantes empêchant l'accomplissement des tâches habituelles de production fondées sur des indicateurs de rendement.
* **Critère 2 — Absence systémique de moyens de transport :** Présentation de relevés scolaires vérifiés ou d'attestations des registres publics prouvant que le candidat n'a jamais suivi de formation standard à la conduite automobile ni obtenu de permis de conduire. Ce critère objectif valide l'impossibilité structurelle de présence physique, isolant le transport comme un obstacle insurmontable au déplacement conventionnel sur le lieu de travail.

---

## 3. Principe d'Information Minimale et Ségrégation des Données

L'architecture de validation HBEPA repose sur une norme stricte de minimisation des données. Les antécédents médicaux détaillés, les dossiers cliniques complets et les rapports diagnostiques sans lien direct sont définitivement exclus de l'écosystème de données ordinaire de l'entreprise.

| Informations explicitement requises | Informations strictement interdites de collecte |
| :--- | :--- |
| Attestation définitive d'une affection clinique admissible ou d'un statut de handicap systémique. | Dossiers médicaux complets, archives cliniques historiques ou notes détaillées de consultation médicale. |
| Documentation précise des limitations fonctionnelles directement liées à l'aménagement demandé. | Antécédents médicaux sans rapport, comptes rendus chirurgicaux antérieurs ou diagnostics physiques indépendants. |
| Durée prévisible des obstacles liés aux tâches et des restrictions systémiques. | Plans de traitement thérapeutique détaillés, historiques de prescription ou indicateurs d'observance médicamenteuse. |
| Validation officielle de l'inscription professionnelle du praticien chargé de l'examen clinique. | Antécédents génétiques familiaux, dossiers historiques de santé mentale ou données diagnostiques étrangères au travail. |

---

## 4. Flux de Travail Administratif Étape par Étape

Le dossier d'un candidat doit suivre linéairement la séquence administrative suivante pour finaliser la vérification :

* **Étape 1 — Dépôt et soumission des justificatifs :** Le candidat téléverse de manière sécurisée ses justificatifs médicaux vérifiés et ses relevés relatifs à l'éducation à la conduite sur le portail dédié à la validation.
* **Étape 2 — Évaluation médicale indépendante :** Un référent santé au travail dûment habilité et légalement qualifié, ou un spécialiste des aménagements liés au handicap, procède à un examen isolé des données cliniques et de mobilité.
* **Étape 3 — Transmission d'une certification binaire :** Afin de préserver la confidentialité, le référent supprime toute terminologie diagnostique clinique du dossier et transmet uniquement une chaîne binaire de statut structurel au directeur de la conformité RH : `Admissible` (*Eligible*), `Informations supplémentaires requises` (*Additional Information Required*) ou `Non admissible` (*Not Eligible*).
* **Étape 4 — Activation de l'infrastructure et des accès :** Dès réception du code `Admissible`, le directeur de la conformité RH se coordonne avec la sécurité réseau pour autoriser les jetons d'accès VPN d'entreprise et mettre à jour les flux standard de suivi du temps et de la paie.

---

## 5. Garde-Fous Réglementaires et de Non-Discrimination

* **Séparation médicale absolue :** Les dossiers médicaux doivent demeurer stockés au sein d'une base de données indépendante entièrement cloisonnée par rapport aux logiciels ordinaires du personnel et de la paie. Les supérieurs hiérarchiques ordinaires n'ont aucun accès aux variables diagnostiques détaillées.
* **Interdiction de toute disqualification automatisée :** Les échéances d'examen périodique ou les étapes de recertification technique doivent s'exécuter selon des règles objectives d'entreprise et ne jamais être détournées comme outils administratifs de pression ou de surveillance biométrique continue.
* **Vérification du pare-feu :** Les systèmes de paie de l'entreprise sont expressément hermétiques au contexte médical. Les états de rémunération sont traités exclusivement à partir des journaux de suivi de présence et de codes spécifiques de classification d'aménagement, prévenant toute fuite de données discriminatoire.
