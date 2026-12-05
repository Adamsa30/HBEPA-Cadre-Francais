# Gestion du Cycle de Vie HBEPA : Lignes Directrices de Rechute et de Sortie

**Référence du document :** `HBEPA-OPS-03` | **Statut :** Modèle de politique pour examen | **Date de publication :** Août 2026  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

> **Résumé exécutif :** Ce protocole opérationnel régit la transition d'un participant à travers les périodes d'évaluation structurelle fixes de 30, 60 et 90 jours du modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Il établit un cadre explicite et juridiquement vérifiable conciliant les exigences de gestion des risques de l'entreprise et les objectifs structurels de maintien dans l'emploi. En séparant strictement la coordination administrative de la confidentialité médicale, ces lignes directrices garantissent la conformité au droit du travail fondamental tout en prévenant toute rupture automatique du contrat de travail.

---

## 1. Périodes d'Évaluation du Cycle de Vie

Le modèle HBEPA fonctionne exclusivement au sein de fenêtres temporelles strictes et prédéterminées, conçues pour vérifier la présence technique, évaluer l'adéquation systémique et protéger les actifs de l'organisation sans recourir à des systèmes de surveillance continue.

### Période 1 : Contrôle de Conformité Technique à 30 Jours
Les 30 premiers jours portent strictement sur la validation de la connexion réseau sécurisée et l'intégrité de l'authentification.

* **Déclencheur opérationnel :** Séquence d'examen générée par le système exécutée précisément au 30e jour du statut d'aménagement actif.
* **Critères d'évaluation :** Rapprochement automatisé comparant les journaux du fournisseur d'identité (IdP) à la persistance des sessions du tunnel VPN d'entreprise.
* **Voie A (Conformité) :** La concordance régulière des horodatages valide la période et fait progresser le participant en toute sécurité vers l'intervalle de 60 jours.
* **Voie B (Rechute technique) :** En cas de discordance d'horodatage (par exemple, des pointages électroniques enregistrés sans authentification active sur le réseau d'entreprise), un examen formel mené par un responsable humain est déclenché.
* **Protocole d'intervention :** L'administrateur de la sécurité réseau doit accorder un délai documenté et transparent pour corriger les erreurs techniques ou de configuration logicielle avant toute décision défavorable définitive.

### Période 2 : Examen de Continuité et d'Engagement à 60 Jours
La deuxième période oriente l'évaluation vers la conformité administrative et la viabilité organisationnelle poste par poste.

* **Déclencheur opérationnel :** Séquence politique automatisée exécutée au 60e jour.
* **Critères d'évaluation :** Analyse de la fréquence des demandes de rectification de pointage et de l'alignement systémique avec les exigences de coordination des équipes.
* **Voie A (Conformité) :** Le participant maintient une intégrité totale de déclaration et de respect des horaires, ce qui le fait progresser automatiquement vers la dernière période du cycle de vie de 90 jours.
* **Voie B (Rechute administrative) :** Déclenchée en cas d'absences non approuvées récurrentes ou d'omission d'enregistrement des plages horaires programmées.
* **Protocole d'intervention :** Le directeur de la conformité RH engage une évaluation individualisée afin d'examiner l'impact structurel global. Si le fonctionnement des équipes subit une perturbation majeure, des protocoles secondaires de dialogue interactif sont réactivés pour déterminer des solutions alternatives.

### Période 3 : Porte de Sortie et de Transition à 90 Jours
Le seuil des 90 jours marque la limite maximale formelle du cycle de vie de la période d'aménagement initiale.

* **Déclencheur opérationnel :** Séquence calendaire d'expiration déclenchée au 90e jour.
* **Voie A (Retour au statut de base) :** Si les obstacles liés à la santé ou au transport sont résolus, les profils informatiques spécifiques sont désactivés et le salarié reprend ses tâches habituelles de production.
* **Voie B (Réautorisation du programme) :** Si les limitations fonctionnelles sévères persistent, un cycle rigoureux de recertification médicale est engagé afin d'éviter toute rupture du contrat de travail.
* **Voie C (Sortie du programme) :** Le statut d'aménagement prend fin à l'échéance si ni le retour au poste de base ni la recertification médicale ne sont finalisés.

---

## 2. Protocole de Réautorisation et de Recertification du Programme

Pour prolonger une période HBEPA en toute sécurité au-delà du plafond de 90 jours, la matrice impose une séquence stricte protégée sur le plan de la confidentialité :

1. **Notification objective d'échéance :** Le directeur de la conformité RH examine les échéances à venir et déclenche un avis administratif. Ces avis ne doivent jamais servir de moyen de pression ni créer un obstacle à l'emploi.
2. **Mise à jour clinique selon le principe d'information minimale :** Le référent santé au travail sollicite une mise à jour auprès du médecin traitant du salarié. Cette mise à jour porte exclusivement sur les restrictions fonctionnelles empêchant les déplacements professionnels ou l'exécution des tâches attribuées.
3. **Transmission d'une autorisation binaire :** Le référent évalue la mise à jour médicale de manière indépendante. Les dossiers médicaux détaillés demeurent strictement isolés. Seul un code opérationnel binaire est transmis à la paie et aux RH : `Admissible` (*Eligible*) ou `Non admissible` (*Not Eligible*).
4. **Réinitialisation du profil :** Après confirmation positive, l'administrateur de la sécurité réseau réactive les paramètres de pointage, réinitialisant le journal d'audit immuable pour une nouvelle séquence d'évaluation de 30, 60 ou 90 jours.

---

## 3. Garde-Fous Juridiques et Administratifs de Protection

Afin de répondre aux exigences des cliniques juridiques universitaires et des laboratoires RH d'entreprise, le modèle HBEPA intègre trois garde-fous réglementaires permanents de sortie sécurisée :

* **Interdiction de toute rupture automatique :** L'expiration structurelle ou la fin administrative d'une période HBEPA ne doit jamais entraîner automatiquement un licenciement. L'employeur conserve l'entière responsabilité du maintien de ses effectifs.
* **Séquençage obligatoire des aménagements raisonnables :** Avant toute sortie du dispositif, l'employeur doit procéder à un examen approfondi poste par poste afin de vérifier si des aménagements classiques, des tâches adaptées ou un congé médical ordinaire demeurent accessibles en vertu du droit du handicap applicable.
* **Clause d'indépendance en matière de cybersécurité :** Aucune décision administrative défavorable ne peut être prise sur la seule base d'une alerte réseau automatisée ou d'une discordance informatique. Une enquête approfondie menée par un responsable humain doit analyser l'intégrité du réseau d'entreprise avant tout constat d'irrégularité ou toute sanction.

---

> **Statut de la politique :** Ce document est élaboré à titre de proposition politique à des fins de recherche et de discussion. Il ne crée pas de droit légal existant à rémunération sans exécution des tâches professionnelles et ne constitue pas un avis juridique. Toute mise en œuvre requiert un examen préalable par des professionnels qualifiés en droit du travail, droits des personnes handicapées, réglementation du temps de travail, protection des données, cybersécurité, ressources humaines et affaires législatives.
