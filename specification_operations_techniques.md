# Spécification des Opérations Techniques — Aménagement pour la Préservation de l'Emploi

**Proposition :** Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)  
**Auteure :** Anna Rashae Adamina  
**Statut :** Cadre politique proposé pour examen juridique, associatif, RH et législatif  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Objet

Cette spécification établit les contrôles opérationnels proposés pour un Aménagement pour la Préservation de l'Emploi à Domicile dans lequel un salarié approuvé peut demeurer employé, suivre l'horaire approuvé depuis son domicile, pointer électroniquement à l'arrivée et au départ et être dispensé des tâches habituelles de production pendant la durée de l'aménagement approuvé.

Le système est divisé en trois portes principales de validation :
1. **Porte de sécurité réseau**
2. **Porte de suivi du temps de travail et de la paie**
3. **Porte de validation médicale**

Ces portes visent à protéger les salariés, les employeurs, les systèmes de paie, les informations médicales et l'intégrité du programme proposé.

---

## 2. Porte de Sécurité Réseau

### 2.1 Objet
La Porte de sécurité réseau vérifie que les activités de pointage et de gestion de l'aménagement proviennent d'un salarié autorisé et d'un appareil ou d'une méthode d'authentification autorisés. Le système de sécurité doit vérifier l'identité sans exiger du salarié qu'il divulgue des informations médicales inutiles.

### 2.2 Authentification
Un salarié doit s'authentifier avant d'accéder au système de pointage de l'aménagement. Les méthodes d'authentification acceptables comprennent :
* Identifiant et mot de passe ;
* Authentification multifacteurs (MFA) ;
* Application d'authentification ;
* Clé de sécurité matérielle ;
* Authentification biométrique approuvée ; ou
* Tout autre mécanisme d'authentification approuvé par l'employeur.

L'authentification multifacteurs doit être exigée chaque fois que cela est techniquement possible.

### 2.3 Sécurité des appareils
Un employeur peut exiger des garanties techniques raisonnables, notamment :
* Mises à jour de sécurité du système d'exploitation à jour ;
* Versions de navigateur prises en charge ;
* Logiciels de sécurité des terminaux ;
* Communications chiffrées ;
* Protection par verrouillage d'écran ;
* Protection contre les logiciels malveillants ; et
* Expiration automatique de session.

Le salarié ne doit pas être tenu d'acheter un équipement spécialisé à moins que la politique applicable ne prévoie un mécanisme approprié de fourniture ou de remboursement.

### 2.4 Authentification du pointage
Au début d'une période d'aménagement approuvée, le salarié doit :
1. S'authentifier ;
2. Sélectionner **Pointage d'arrivée** (*Clock In*) ;
3. Recevoir un horodatage ;
4. Recevoir confirmation que l'arrivée a été enregistrée ; et
5. Conserver l'accès à son relevé de pointage.

À la fin de la période approuvée, le salarié sélectionne **Pointage de départ** (*Clock Out*) et reçoit un horodatage correspondant. Le système doit empêcher tout salarié de modifier silencieusement les horodatages historiques.

### 2.5 Journalisation d'audit
Le système doit conserver un enregistrement d'audit immuable contenant, selon le cas :
* Identifiant du salarié ;
* Date ;
* Horodatage d'arrivée ;
* Horodatage de départ ;
* Événement d'authentification ;
* Corrections de pointage ;
* Modifications administratives ;
* Statut d'approbation ; et
* Événements de sécurité générés par le système.

Les journaux d'audit doivent être conservés conformément aux obligations applicables en matière d'emploi, de paie, de confidentialité et d'archivage.

### 2.6 Procédure en cas d'incident de sécurité
Si un accès non autorisé est détecté :
1. Le compte peut être temporairement suspendu.
2. Le salarié doit être informé lorsque cela est approprié.
3. Le personnel de sécurité doit enquêter sur l'événement.
4. Les dossiers de paie doivent être préservés.
5. Aucune décision relative à l'aménagement ne doit être prise automatiquement du seul fait d'un incident de cybersécurité.
6. Les mesures correctives doivent être documentées.

---

## 3. Porte de Suivi du Temps de Travail et de la Paie

### 3.1 Objet
La Porte de suivi du temps de travail sépare le temps d'emploi et l'admissibilité à la rémunération de l'activité ordinaire de production. Comme le modèle proposé prévoit expressément des périodes sans attribution de tâches ordinaires, la structure de rémunération doit être explicitement définie plutôt que de présumer que les règles salariales ordinaires autorisent automatiquement le paiement du temps non productif.

### 3.2 Horaire approuvé
Chaque salarié approuvé doit disposer d'un calendrier écrit précisant :
* L'heure de début approuvée ;
* L'heure de fin approuvée ;
* Les jours ouvrés approuvés ;
* Le fuseau horaire applicable ;
* Les pauses repas, le cas échéant ;
* Les périodes de repos, le cas échéant ;
* Les règles d'heures supplémentaires, le cas échéant ; et
* Les dates d'effet de l'aménagement.

### 3.3 Enregistrement d'arrivée
Un pointage d'arrivée valide génère un événement contenant :
```text
Identifiant salarié + Date + Heure de début + Statut d'aménagement
```
Le système ne doit pas traiter un pointage d'arrivée comme la preuve que des tâches ordinaires ont été accomplies. Il établit uniquement que le salarié est entré dans la période d'aménagement approuvée.

### 3.4 Enregistrement de départ
Un pointage de départ valide génère :
```text
Identifiant salarié + Date + Heure de fin + Statut d'aménagement
```
Le système calcule l'intervalle programmé conformément aux règles de rémunération approuvées par l'employeur.

### 3.5 Interdiction de toute fausse certification de travail
Le salarié ne doit jamais être tenu de certifier que des tâches ordinaires ont été accomplies lorsque l'aménagement approuvé l'en dispense expressément. Le système de pointage doit donc distinguer :
* Le temps de présence au titre de l'aménagement ;
* Le travail productif accompli ;
* Le temps d'aménagement non productif approuvé ;
* Les périodes de repas et de repos ; et
* Les absences non approuvées.

### 3.6 Intégration de la paie
Le système d'aménagement ne doit transmettre que les informations nécessaires au traitement de la paie. Un enregistrement de paie peut contenir :

| Champ | Objet |
| :--- | :--- |
| **Identifiant salarié** | Identifie le salarié |
| **Période de paie** | Établit la période de rémunération |
| **Heures approuvées** | Calcule la rémunération |
| **Code d'aménagement** | Identifie le statut approuvé |
| **Statut heures supplémentaires** | Applique les règles salariales applicables |
| **Corrections** | Documente les ajustements autorisés |

Les dossiers médicaux ne doivent jamais être transmis à la paie pour justifier l'aménagement.

### 3.7 Corrections de pointage
Si un salarié oublie de pointer à l'arrivée ou au départ :
1. Le salarié soumet une demande de correction.
2. Le système enregistre l'événement manquant d'origine.
3. Le salarié indique l'heure réelle au mieux de sa connaissance.
4. Un administrateur habilité examine la correction lorsque cela est requis.
5. La correction finale est consignée de manière permanente.

Les administrateurs ne doivent pas écraser silencieusement les enregistrements historiques.

### 3.8 Heures supplémentaires
Le système doit signaler automatiquement les heures susceptibles d'ouvrir droit à des heures supplémentaires. Un employeur ne peut utiliser la classification d'aménagement pour contourner les obligations légales en matière de durée du travail et de rémunération. Toute politique relative aux heures supplémentaires doit être examinée au regard du droit applicable avant sa mise en œuvre.

### 3.9 Litige salarial
Si un salarié conteste sa rémunération :
1. Le salarié reçoit l'accès à ses relevés de pointage pertinents.
2. Le service de la paie examine la période contestée.
3. Les corrections sont documentées.
4. Le salarié reçoit l'explication applicable.
5. Toute régularisation salariale légalement due est traitée rapidement.

---

## 4. Porte de Validation Médicale

### 4.1 Objet
La Porte de validation médicale détermine si une personne satisfait aux exigences médicales ou liées au handicap définies par la politique applicable. Elle ne doit pas devenir un mécanisme de collecte illimitée de dossiers médicaux.

### 4.2 Principe d'information minimale
Seules les informations raisonnablement nécessaires pour déterminer l'admissibilité doivent être demandées. Le système doit distinguer :

* **Informations requises pour la décision :**
  * Existence d'une affection admissible ou d'un handicap, le cas échéant ;
  * Limitations fonctionnelles pertinentes pour l'aménagement sollicité ;
  * Durée prévisible ;
  * Restrictions pertinentes ; et
  * Certification professionnelle lorsque requise.
* **Informations qui ne doivent généralement pas être exigées :**
  * Antécédents médicaux sans rapport ;
  * Diagnostics sans rapport ;
  * Dossiers médicaux complets ;
  * Comptes rendus de traitement sans rapport ;
  * Antécédents médicaux familiaux ; ou
  * Informations cliniques détaillées inutiles à la décision d'aménagement.

### 4.3 Examen indépendant
La documentation médicale doit être examinée par un professionnel de santé au travail habilité, un spécialiste des aménagements liés au handicap ou un autre évaluateur légalement qualifié plutôt que par le personnel ordinaire de la paie.

L'évaluateur rend une décision limitée à :
* `Admissible` (*Eligible*)
* `Informations supplémentaires requises` (*Additional Information Required*)
* `Non admissible` (*Not Eligible*)

L'évaluateur transmet uniquement les informations nécessaires à la décision d'aménagement à l'administrateur des aménagements de l'employeur.

### 4.4 Confidentialité des données du salarié
La documentation médicale doit être conservée séparément des dossiers ordinaires du personnel et de la paie, avec un accès strictement limité aux personnes autorisées. Chaque accès doit être journalisé. Le supérieur hiérarchique d'un salarié reçoit généralement uniquement les informations relatives à l'aménagement et aux restrictions applicables, et non des détails diagnostiques superflus.

### 4.5 Période de validation
Chaque approbation doit préciser :
* La date d'approbation ;
* La date d'effet ;
* La date d'expiration ou de réexamen ;
* L'aménagement approuvé ;
* Les restrictions applicables ; et
* Les modalités de réexamen.

Le salarié ne doit pas avoir à soumettre de manière répétée des justificatifs médicaux identiques du seul fait d'un contrôle administratif, sauf si une mise à jour est légitimement nécessaire.

### 4.6 Recertification
Si la politique autorise une recertification périodique, l'employeur doit préciser les circonstances objectives qui la déclenchent, par exemple :
* L'expiration de la certification médicale initiale ;
* Un changement substantiel de situation ;
* Une demande du salarié portant sur un aménagement matériellement différent ; ou
* Un réexamen périodique légalement autorisé.

La recertification ne doit jamais servir de moyen de harcèlement ni d'obstacle injustifié au maintien dans l'emploi.

---

## 5. Processus Décisionnel en Trois Portes

Le système complet fonctionne dans l'ordre suivant :

1. **Porte 1 — Validation médicale :** Déterminer si la personne remplit les critères d'admissibilité applicables. *(Résultat : `Approuvé` / `Informations supplémentaires` / `Refusé`)*
2. **Porte 2 — Autorisation de l'aménagement :** En cas d'admissibilité médicale, définir les modalités précises de l'aménagement :
   * Statut à domicile ;
   * Horaire ;
   * Durée ;
   * Modalités de rémunération ;
   * Procédures d'absence ; et
   * Date de réexamen.
3. **Porte 3 — Activation réseau et pointage :** Une fois autorisé :
   1. Créer le profil d'aménagement du salarié ;
   2. Activer l'authentification sécurisée ;
   3. Paramétrer l'horaire approuvé ;
   4. Activer la fonctionnalité de pointage arrivée/départ ;
   5. Relier les heures approuvées à la paie ; et
   6. Démarrer la journalisation d'audit.

---

## 6. Séparation des Systèmes

L'architecture doit maintenir des environnements logiques distincts pour :

```text
Informations médicales
        ↓ (accès restreint)
Administration des aménagements
        ↓ (informations opérationnelles limitées)
Pointage
        ↓ (heures approuvées uniquement)
Paie
```

Cette séparation empêche la paie et les supérieurs hiérarchiques ordinaires de recevoir des informations médicales inutiles.

---

## 7. Contrôles Anti-Fraude et Anti-Abus

Le cadre proposé doit protéger contre les abus tant du côté du salarié que de l'employeur. Les contrôles peuvent inclure :
* Authentification multifacteurs ;
* Relevés de temps immuables ;
* Journaux d'audit des administrateurs ;
* Détection des doubles pointages ;
* Alertes de connexion inhabituelle ;
* Corrections de temps documentées ;
* Réexamen périodique de l'aménagement ;
* Séparation des données médicales et de paie ; et
* Procédures formelles de recours.

Le système ne doit pas qualifier automatiquement un salarié de fraudeur du seul fait d'une anomalie. Une enquête doit avoir lieu avant toute mesure défavorable.

---

## 8. Fin de l'Aménagement

Un aménagement peut prendre fin lorsque :
* Sa période autorisée expire ;
* Le salarié demande sa cessation ;
* Le salarié ne remplit plus les critères d'admissibilité applicables ;
* Un autre dispositif efficace est établi d'un commun accord ; ou
* Un autre fondement légalement admissible existe.

La fin de l'aménagement ne doit pas entraîner automatiquement la rupture du contrat de travail. L'employeur doit d'abord vérifier si un autre aménagement raisonnable ou une autre modalité d'emploi est disponible.

---

## 9. Exigence d'Examen Législatif

Avant que ce modèle ne puisse devenir un programme statutaire exécutoire, les législateurs et les juristes doivent déterminer :
1. Si la rémunération du temps consacré uniquement à l'aménagement est juridiquement admissible.
2. Si la législation fédérale sur le temps de travail doit être modifiée.
3. Si les législations régionales ou locales du travail doivent être modifiées.
4. Comment le droit de la non-discrimination liée au handicap s'articule avec le programme.
5. Si le programme doit être obligatoire ou volontaire pour les employeurs.
6. Qui doit financer la rémunération.
7. Comment fonctionnent les avantages sociaux du salarié.
8. Quels critères d'admissibilité médicale doivent s'appliquer.
9. Comment assurer la prévention de la fraude sans surveillance excessive.
10. Si un programme pilote limité doit précéder une législation permanente.

---

## 10. Principe Technique Fondamental

Le système proposé ne doit jamais exiger d'un salarié qu'il prétende avoir accompli un travail dont l'aménagement le dispense expressément. Le système doit plutôt identifier de manière transparente cette période comme :

> **Temps d'aménagement approuvé pour la préservation de l'emploi** (*Approved Employment Preservation Accommodation Time*)

L'objectif du cadre proposé n'est donc pas de déguiser un temps non productif en travail productif. Il vise à créer un statut d'emploi transparent et vérifiable que les décideurs publics puissent évaluer comme une alternative crédible à la rupture complète de la relation d'emploi.

---

## 11. Déclaration Politique Finale

L'Aménagement pour la Préservation de l'Emploi à Domicile est proposé comme un cadre expérimental de politique d'emploi et de handicap. Son postulat central est que, dans des circonstances rigoureusement encadrées, la préservation d'une relation d'emploi peut constituer un objectif politique distinct de la maximisation de la productivité du salarié.

La proposition appelle donc à des recherches visant à déterminer si un système juridiquement structuré, sécurisé, médicalement validé et conforme au droit du temps de travail peut permettre à certaines personnes admissibles de maintenir un emploi depuis leur domicile sans tâches ordinaires de production. Toute mise en œuvre requiert l'examen préalable d'avocats spécialisés en droit du travail, d'organisations de défense des droits des personnes handicapées, de professionnels des ressources humaines, de législateurs, de spécialistes de la durée du travail, d'experts en cybersécurité et des salariés concernés avant toute adoption.
