# Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)

**FAQ Technique Synthétique — Résumé de l'Architecture et de la Conformité**  
**Addendum au Portefeuille des Opérations Techniques HBEPA**  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

### Q1 : Quel est l'objectif principal de la couche de sécurité technique au sein du modèle HBEPA ?
La couche de sécurité technique vérifie que l'activité de gestion de l'aménagement à distance et d'enregistrement du temps provient exclusivement d'un salarié authentifié utilisant un appareil autorisé. Elle établit un journal sécurisé, vérifiable et définitif de présence autorisée sans collecter ni exposer de données médicales personnelles inutiles.

### Q2 : Comment l'identité et la présence sont-elles validées sans recourir à une surveillance continue du salarié ?
Le cadre intègre des outils d'authentification d'entreprise standard via une couche multicouche de fournisseur d'identité (IdP). Les points de contrôle de validation de sécurité exigent :
1. La persistance d'un tunnel de réseau privé virtuel (VPN) d'entreprise sécurisé ;
2. Des jetons d'authentification multifacteurs (MFA) ou des clés de sécurité matérielles ; et
3. Des horodatages serveur synchronisés de pointage à l'arrivée et au départ.

### Q3 : Le modèle de vérification de présence HBEPA est-il conforme à la législation sur le suivi du temps de travail et de la rémunération ?
Oui. Conformément aux normes de suivi du temps de travail (telles que le *Fair Labor Standards Act* — FLSA aux États-Unis et les cadres réglementaires d'aménagement du temps), une présence réseau active et authentifiée à distance est explicitement classée comme temps de suivi indemnisable dans le cadre d'une politique formelle approuvée par l'employeur. Le système de gestion des temps convertit les journaux de connexion et de déconnexion réseau en intervalles de pointage objectifs et vérifiables, distinguant le statut d'aménagement des indicateurs de tâches ordinaires.

### Q4 : Comment l'architecture gère-t-elle les discordances structurelles de données ou les indicateurs d'authentification anormaux ?
Toute divergence (par exemple, un pointage d'arrivée actif enregistré sans jeton VPN d'entreprise simultané et vérifié) déclenche instantanément un indicateur administratif automatisé en vue d'un examen de conformité mené par un humain. L'infrastructure empêche toute modification silencieuse des enregistrements historiques et garantit une possibilité explicite de résoudre ou de corriger les anomalies techniques avant tout changement de statut dans le programme.

### Q5 : Quels contrôles techniques garantissent une ségrégation stricte entre le dossier médical du salarié et la paie de l'entreprise ?
Le réseau opérationnel établit des environnements logiques de données entièrement isolés avec des flux de travail interservices strictement encadrés :
* **Porte de validation médicale :** Accessible uniquement au référent santé au travail, hébergeant les justificatifs médicaux bruts et les paramètres de restriction clinique.
* **Transmission du statut administratif :** Limite les notifications sortantes aux seules balises opérationnelles binaires : `Admissible` (*Eligible*), `Informations supplémentaires requises` (*Additional Information Required*) ou `Non admissible` (*Not Eligible*).
* **Transmission des données de paie :** Reçoit uniquement un code d'aménagement d'entreprise spécifique et transparent ainsi que le total des heures vérifiées. Les systèmes de paie demeurent totalement hermétiques aux paramètres de santé sous-jacents.

### Q6 : Comment le système équilibre-t-il l'atténuation des risques pour l'employeur et les garde-fous de protection du salarié ?
Le système impose des évaluations cycliques courtes et itératives (points de contrôle fixes à 30, 60 ou 90 jours) qui préviennent toute stagnation non suivie du programme. Parallèlement, les règles du dispositif énoncent explicitement que la fin ou l'expiration d'une période HBEPA ne peut jamais déclencher automatiquement un licenciement. L'organisation doit impérativement mener au préalable un dialogue interactif complet et explorer les aménagements raisonnables classiques du poste de travail.

---

> **Note institutionnelle :** Cette FAQ technique constitue un référentiel opérationnel conçu pour les examens législatifs, les cliniques juridiques universitaires et les acteurs de l'innovation en politiques de ressources humaines qui étudient les frontières de l'inclusivité systémique et des dispositifs de maintien dans l'emploi.
