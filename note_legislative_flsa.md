# Note Politique et Législative : Alignement sur le Droit du Temps de Travail (FLSA)

**Indemnisation Fondée sur la Présence, Ségrégation de la Paie (`HBEPA-PRES`) et Audit Anti-Fraude des Salaires**  
**Identifiant du document :** `LEG-BRIEF-FLSA-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Avis sur la portée législative :** La présente note analyse la manière dont le cadre proposé d'**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)** s'articule avec la législation fédérale américaine sur le temps de travail (*Fair Labor Standards Act*, `29 U.S.C. § 201 et seq.`) et les lois étatiques sur le paiement des salaires (`Ind. Code § 22-2-2`, `§ 22-2-5`, `§ 22-2-9`). Elle propose des options de rédaction législative sans prétendre que le droit actuel impose automatiquement l'indemnisation d'une présence non productive en l'absence d'adoption volontaire ou législative.

---

## 1. Problématique Statutaire : L'Impasse du « Tout ou Rien » Productif

Dans les modèles conventionnels d'emploi, un salarié confronté à une affection chronique épisodique sévère, à des obstacles neurodéveloppementaux d'exécution des tâches ou à une exclusion systémique de mobilité se heurte à une rupture brutale :

* **Exigence intégrale de production :** Les employeurs lient généralement le maintien dans les effectifs à des quotas standard de rendement, sans mécanisme structuré permettant de préserver l'emploi actif et la couverture santé durant une période de stabilisation.
* **Risque de fausse certification :** Les arrangements informels enregistrant du temps de stabilisation non productif sur des feuilles de temps de production standard exposent l'employeur et le salarié à un risque de fausse déclaration au regard des obligations comptables (`29 C.F.R. Part 516`).

---

## 2. Les Quatre Contrôles HBEPA de Conformité Salariale et Anti-Fraude

| Dimension statutaire | Référence juridique | Contrôle architectural HBEPA |
| :--- | :--- | :--- |
| **1. Temps indemnisable et journée continue** | `29 U.S.C. § 203(g)` et `29 C.F.R. § 785.11` | Les bornes authentifiées de poste (`clock_in_utc` à `clock_out_utc`) via VPN chiffré + MFA `NIST SP 800-63 AAL2` définissent des intervalles vérifiables de présence indemnisable (`suite_reference_technique_entreprise.md`, Module 5). |
| **2. Classification transparente de paie (`HBEPA-PRES`)** | `29 C.F.R. Part 516` (Tenue des registres) | Chaque plage est enregistrée sous **`HBEPA-PRES`** (*Temps d'aménagement approuvé pour la préservation de l'emploi*) avec `productive_work_certified = FALSE` (`schema_base_donnees.sql`), éliminant toute fausse certification de travail productif. |
| **3. Salaire minimum, heures supplémentaires et accord écrit** | `29 U.S.C. §§ 206–207` et `Ind. Code § 22-2-2` | Les `Formulaires HBEPA-101` et `HBEPA-505` fixent par écrit une rémunération au moins égale au minimum légal, exigent une autorisation écrite préalable pour toute heure supplémentaire et déclenchent une alerte automatique au-delà de `40,0 h/semaine` (`rapprochement_hebdomadaire.py`). |
| **4. Piste d'audit immuable et règlement des litiges** | `Ind. Code § 22-2-5` et `§ 22-2-9` | Tous les horodatages sont scellés dans `immutable_audit_log` (chaîne `SHA-256` + déclencheurs WORM), tandis que les écarts sont régularisés en toute transparence via le **`Formulaire HBEPA-303`** sans retenue punitive. |

---

## 3. Clarifications Législatives et Réglementaires Recommandées (`Loi HBEPA`, Art. 6 et 9)

Afin de lever toute incertitude réglementaire pour les employeurs volontaires et les participants au programme pilote de 12 mois (`formulaire_proposition_loi_congres.md`), le cadre HBEPA propose trois clauses statutaires de sauvegarde :

1. **Codification de la catégorie d'aménagement par présence :** Reconnaître explicitement le *Temps d'aménagement approuvé pour la préservation de l'emploi* (`HBEPA-PRES`) comme une classification légale et volontaire distincte du travail productif ordinaire.
2. **Clause de sauvegarde relative à la dispense de quotas :** Préciser que la dispense temporaire des quotas de production durant des blocs fixes de **30, 60 ou 90 jours** n'invalide pas les règles de classification (`29 C.F.R. § 541.201`) lorsqu'elle est formalisée par écrit (`Formulaire HBEPA-101`).
3. **Étude de 180 jours du Département du Travail et programme pilote :** Charger le Département du Travail d'évaluer l'articulation avec les lois étatiques sur les salaires, les crédits d'impôt compensatoires (`25 %–50 %`) et les normes cryptographiques d'audit anti-fraude.
