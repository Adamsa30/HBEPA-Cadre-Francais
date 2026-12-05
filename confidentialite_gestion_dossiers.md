# Cadre de Confidentialité et de Gestion des Dossiers — HBEPA

**Référence du document :** `HBEPA-PRM-06` | **Statut :** Cadre de normes techniques proposé  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Objet et Mandat Fondamental de Confidentialité

Ce cadre établit les protocoles opérationnels requis pour isoler, sécuriser et gouverner les enregistrements au sein du modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Comme cette architecture dissocie la présence structurelle à distance d'un salarié des tâches professionnelles habituelles, elle exige une approche spécifique et vérifiable des journaux médicaux et système. Le mandat fondamental de la politique impose que les dossiers d'admissibilité médicale d'un salarié demeurent totalement cloisonnés par rapport aux supérieurs hiérarchiques, à l'encadrement opérationnel et aux équipes de paie de l'entreprise.

---

## 2. Isolation Logique des Données et Environnements Séparés

Afin de garantir la protection des données et la conformité réglementaire, le système HBEPA sépare strictement les informations en trois environnements logiques sans chevauchement. Cette architecture prévient toute contamination croisée des métadonnées et satisfait aux normes de protection de la vie privée dès la conception (*privacy-by-design*) évaluées par les cliniques juridiques :

* **Environnement du référentiel médical :** Héberge les dossiers diagnostiques sensibles, les relevés d'éducation à la conduite et les justificatifs de validation clinique. Accès strictement réservé au référent santé au travail ou aux évaluateurs médicaux habilités.
* **Coffre-fort de gestion des aménagements :** Conserve les paramètres administratifs, notamment les horaires approuvés, les dates d'effet de l'aménagement, les durées opérationnelles et les calendriers de renouvellement.
* **Interface de pointage et de paie :** Collecte les horodatages quotidiens immuables d'arrivée et de départ ainsi que les journaux sécurisés de session VPN. Transmet uniquement les indicateurs de présence et le décompte des heures approuvées aux bases de données de paie.

---

## 3. Contrôle d'Accès, Journalisation et Intégrité de la Piste d'Audit

L'accès aux informations dans l'ensemble des environnements HBEPA repose sur un modèle strict de confiance zéro (*Zero-Trust*). Chaque point d'accès aux données, téléchargement de fichier ou modification d'état génère une chaîne de journalisation permanente et inaltérable au sein d'une base de données inviolable :

* **Contrôle d'accès administratif basé sur les rôles (RBAC) :** Limite strictement les autorisations administratives aux seuls champs prévus par la matrice RACI. Les supérieurs hiérarchiques directs n'ont aucune visibilité sur les bases de données en dehors de leurs plannings d'encadrement approuvés.
* **Journalisation immuable des points d'accès :** Chaque consultation de fichier ou modification du système est associée côté serveur à un identifiant unique inviolable :
  ```text
  <Identifiant opérateur + Horodatage + Code d'action + Enregistrement ciblé + Empreinte de sécurité>
  ```
* **Interdiction de toute modification historique silencieuse :** Les ajustements administratifs ou corrections de pointage ne peuvent jamais écraser l'historique d'origine. Le système conserve de manière permanente l'événement initial manquant ou signalé dans la chronologie d'audit.

---

## 4. Calendrier de Conservation des Données et Protocoles de Suppression

Les enregistrements générés au cours d'une période du cycle de vie HBEPA sont soumis à des durées maximales strictes de conservation afin d'éviter tout stockage inutile ou prolongé de fichiers sensibles :

| Catégorie d'enregistrements | Paramètre de durée de conservation | Protocole de suppression et de destruction |
| :--- | :--- | :--- |
| **Documentation clinique et relevés d'éducation à la conduite** | Durée de la période active + 180 jours après la porte de sortie du programme | Effacement cryptographique des clés d'actifs numériques ; destruction certifiée des documents. |
| **Journaux immuables de pointage et métadonnées de session VPN** | 3 ans (aligné sur les règles réglementaires standard de suivi du temps de travail / FLSA) | Purge automatisée des serveurs ; aucune sauvegarde en archivage froid conservée. |
| **Anomalies système, alertes de sécurité et dossiers d'examen humain** | 2 ans après la clôture du dossier d'incident de sécurité | Suppression définitive en base de données ; indicateurs de journalisation agrégés et anonymisés. |

---

## 5. Conformité Réglementaire et Protection Contre les Abus

Cette architecture est conçue pour garantir la conformité aux cadres réglementaires interservices, protégeant les organisations contre les risques liés à la vie privée tout en assurant une sécurité juridique claire :

* **Le signal d'information binaire :** Lors de la transmission d'une confirmation entre services, la Porte de Validation Médicale envoie uniquement un code de statut binaire simplifié (par exemple, `Admissible` ou `Non admissible`) aux ressources humaines, garantissant un secret diagnostique absolu.
* **Audits de présence sans surveillance :** Le système repose intégralement sur la persistance sécurisée de la session auprès du fournisseur d'identité (IdP). Il interdit tout dispositif intrusif tel que l'enregistrement des frappes clavier, le suivi de souris ou la capture vidéo, limitant le contrôle à la seule vérification structurelle de présence.
* **Garde-fous de conformité supervisés par des humains :** Tous les journaux générés par le système, discordances de connexion ou anomalies chronologiques sont acheminés vers une équipe humaine de conformité. Les erreurs réseau automatisées sont structurellement empêchées de déclencher un retrait immédiat du programme ou un licenciement sans validation formelle par un responsable humain.
