# Contribuer au Cadre HBEPA

Merci de l'intérêt que vous portez à l'évolution du cadre politique et de l'architecture technique de référence de l'**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**. Ce dépôt constitue une bibliothèque ouverte destinée aux cliniques juridiques universitaires, aux laboratoires d'innovation RH, aux ingénieurs en cybersécurité, aux chercheurs sur le handicap et aux rédacteurs législatifs.

---

## 1. Garde-Fous Architecturaux Fondamentaux (Obligatoires)

Toute proposition de modification, demande de tirage (*pull request*), prototype technique ou commentaire statutaire doit impérativement préserver les quatre garde-fous structurels non négociables du cadre HBEPA :

1. **Ségrégation médicale stricte (Porte 1) :** Les dossiers cliniques, antécédents diagnostiques et relevés de vérification d'éducation à la conduite doivent demeurer isolés au sein des environnements de santé au travail. Aucune contribution ne peut transmettre de données médicales brutes aux responsables RH, aux supérieurs hiérarchiques ou aux moteurs de paie — uniquement les balises binaires (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`).
2. **Intégrité absolue des déclarations (Porte 3) :** Le cadre HBEPA interdit strictement toute falsification d'indicateurs de productivité ou certification de travail non accompli. Les plages fondées sur la présence doivent toujours être enregistrées en toute transparence sous *Temps d'aménagement approuvé pour la préservation de l'emploi* (`HBEPA-PRES`).
3. **Limitation anti-surveillance :** La vérification des sessions repose exclusivement sur l'authentification cryptographique côté serveur (`IdP`, `MFA` / `FIDO2` et persistance du tunnel `VPN`). Toute contribution introduisant une capture webcam continue, un enregistrement des frappes clavier ou une géolocalisation GPS sera refusée.
4. **Garde-fou contre le licenciement :** L'expiration d'une période de 30, 60 ou 90 jours ou une anomalie technique de session ne peut jamais entraîner une rupture automatique du contrat de travail sans un réexamen interactif documenté conduit par un humain.

---

## 2. Confidentialité et Protection des Données Personnelles

* **Zéro donnée personnelle (PII) ou médicale réelle :** Ne publiez jamais de noms réels (en dehors de l'attribution archivistique publique), d'adresses postales, de numéros d'identification officiels, de numéros de téléphone ni de dossiers médicaux réels dans ce dépôt public.
* **Jeux de test anonymisés :** Tous les tests logiciels, exemples de formulaires et simulations de flux doivent utiliser des identifiants fictifs (par ex. `EMP-2026-0042` ou `[Nom complet du participant]`).

---

## 3. Domaines de Contribution Prioritaires

Les retours structurés et contributions sont particulièrement bienvenus dans les domaines suivants :

* **Analyse juridique et statutaire comparative :** Annotations évaluant le titre I de l'ADA, les clauses de sauvegarde du temps indemnisable (FLSA), l'*Equality Act 2010*, le RGPD ou les dispositifs européens de *maintien dans l'emploi* (FIPHFP / Agefiph).
* **Code de référence cryptographique et IAM :** Améliorations, tests unitaires ou validations de schémas OpenID Connect (`OIDC`) / `NIST SP 800-63` pour `orchestrateur_portes_hbepa.py` et `porte_validation_hbepa.py`.
* **Modélisation fiscale et programmes pilotes :** Modèles d'évaluation empirique, protocoles de laboratoires RH et simulations de crédits d'impôt.
* **Cohérence bilingue :** Maintien de l'alignement terminologique entre [`Adamsa30/HBEPA-Framework`](https://github.com) (anglais) et [`Adamsa30/HBEPA-Cadre-Francais`](https://github.com) (français).

---

## 4. Comment Soumettre une Contribution

1. **Ouvrir d'abord un ticket (*Issue*) :** Pour toute révision politique substantielle, clause statutaire ou évolution architecturale, ouvrez un ticket GitHub décrivant la justification juridique, clinique ou technique.
2. **Dupliquer (*Fork*) et créer une branche :** Créez une branche explicite (par ex. `docs/analyse-comparative` ou `feat/tests-orchestrateur`).
3. **Vérifier le formatage et les tests :** Veillez à la clarté des documents Markdown et vérifiez que toute modification Python s'exécute sans dépendance externe hors de la bibliothèque standard Python.
4. **Soumettre une *Pull Request* :** Référencez l'identifiant du document ou formulaire concerné (`HBEPA-101` à `HBEPA-606`, `GOV-01`, `TRN-01`, `SEC-01`, `EQP-01` ou `LEG-01`) et confirmez le respect des quatre garde-fous architecturaux fondamentaux.

---

## 5. Attribution et Licence

* **Architecte principale :** Anna Rashae Adamina
* **Série archivistique Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`
* **Licence :** Les contributions sont partagées selon les conditions de libre accès du dépôt (`CC-BY-4.0 International` pour les textes politiques) afin de soutenir une évaluation universitaire, juridique et législative transparente.
