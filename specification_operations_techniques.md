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
