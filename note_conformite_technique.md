# Note de Conformité Technique et de Faisabilité

**Annexe du Modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## Section 1 : Vérification de la Présence Numérique et Enregistrement du Temps

### Q1 : Comment un employeur peut-il vérifier la présence à distance si les tâches de production habituelles sont exemptées ?
**R :** La présence est vérifiée au moyen d'une authentification sécurisée sur le réseau informatique de l'entreprise. Le salarié se connecte à un tunnel de réseau privé virtuel (VPN) d'entreprise à l'aide de jetons d'authentification multifacteurs (MFA). Le fournisseur d'identité central (IdP) enregistre la persistance de la session, attestant d'une présence réseau active à distance sans nécessiter d'indicateurs de tâches de production.

### Q2 : Ce modèle est-il conforme à la législation sur le suivi du temps de travail et de la rémunération ?
**R :** Oui. Le système convertit les horodatages de connexion et de déconnexion des sessions en relevés de temps objectifs et vérifiables. Conformément aux normes de suivi du temps de travail (telles que le *Fair Labor Standards Act* — FLSA aux États-Unis et les cadres d'aménagement du temps de travail), une présence réseau active et authentifiée à distance est classée comme temps de suivi indemnisable, établissant un alignement rigoureux avec le droit du travail.

---

## Section 2 : Portes de Gouvernance, d'Admissibilité et de Gestion des Risques

### Q3 : Quelles garanties sont intégrées pour prévenir tout abus ou toute non-conformité ?
**R :** Le cadre repose sur des portes administratives rigoureuses. L'admission au dispositif exige des justificatifs cliniques vérifiés établis par un professionnel de santé précisant les limitations fonctionnelles spécifiques. Les aménagements fonctionnent par périodes d'évaluation fixes de 30, 60 ou 90 jours, et le statut est automatiquement suspendu en cas d'interruption des indicateurs d'authentification réseau.

### Q4 : Quels critères spécifiques régissent l'admissibilité des candidats ?
**R :** Les candidats doivent soumettre un dossier médical attestant d'un handicap entraînant des limitations sévères dans l'exécution des tâches ou des obstacles complexes en matière de transport. En outre, le modèle prévoit la vérification des relevés de notes scolaires afin de confirmer que le candidat n'a jamais suivi de cours standard d'éducation à la conduite, attestant ainsi l'absence systémique d'accès au transport individuel.
