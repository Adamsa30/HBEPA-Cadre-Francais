# Guide de Formation en Entreprise — Cadre HBEPA

**Référence du document :** `HBEPA-TRN-01` | **Statut :** Modèle d'addendum opérationnel  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Concept Politique et Mécanisme Structurel

L'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) représente un paradigme alternatif en matière de maintien dans l'emploi inclusif au sein des entreprises. Déployé comme un dispositif volontaire de rétention à haute valeur ajoutée plutôt que comme une obligation légale rigide, ce modèle crée un parcours professionnel alternatif pour les personnes confrontées à de graves problèmes de santé clinique ou à une absence systémique complète de moyens de transport.

Le modèle dissocie la production opérationnelle continue habituelle de la continuité formelle de la relation de travail. Les participants approuvés enregistrent des plages de présence à distance tout en étant entièrement dispensés des tâches de production habituelles fondées sur des indicateurs de rendement, garantissant ainsi le maintien actif de leur identité professionnelle, de leur intitulé de poste et de leurs avantages sociaux.

---

## 2. Intégrité Absolue des Déclarations et Normes de Paie

Un contrôle opérationnel fondamental du modèle HBEPA réside dans l'interdiction totale de toute fausse certification. Les participants ne doivent jamais déclarer des tâches de production non accomplies ni dénaturer les résultats de leur travail. La présence est plutôt documentée avec précision sous un statut dédié de suivi du temps :

* **Classification des relevés de temps :** Toutes les heures programmées actives sont explicitement traitées sous la désignation transparente *Temps d'aménagement approuvé pour la préservation de l'emploi*.
* **Alignement avec la législation sur le temps de travail (ex. FLSA) :** Conformément aux normes de suivi du temps de travail (telles que le *Fair Labor Standards Act* aux États-Unis), une session réseau active et authentifiée est reconnue comme temps de suivi indemnisable, protégeant ainsi l'employeur contre tout risque réglementaire.
* **Séparation stricte avec la paie :** Les modules de paie d'entreprise traitent uniquement les heures brutes et le code de suivi d'aménagement correspondant. Les services de paie demeurent strictement hermétiques aux dossiers médicaux et aux motifs diagnostiques.

---

## 3. Séquence Quotidienne de Pointage et de Routage Réseau

Afin de garantir la conformité des audits structurels, les participants exécutent une séquence technique synchronisée chaque jour ouvré programmé :

| Étape | Plateforme système et action opérationnelle |
| :--- | :--- |
| **Étape 1** | **Initialisation du VPN :** Établir une passerelle de communication sécurisée en se connectant au tunnel de réseau privé virtuel (VPN) de l'entreprise. |
| **Étape 2** | **Fournisseur d'identité (IdP) :** Exécuter l'authentification sécurisée à l'aide des jetons d'authentification multifacteurs (MFA) attribués ou des clés de sécurité matérielles. |
| **Étape 3** | **Pointage électronique d'arrivée :** Activer le profil d'aménagement dans le système de gestion des temps et recevoir une confirmation d'horodatage sécurisée côté serveur. |
| **Étape 4** | **Persistance de la session :** Maintenir une connexion réseau active à distance pendant toute la durée de la plage horaire approuvée. |
| **Étape 5** | **Pointage électronique de départ :** Sélectionner le pointage de sortie à la fin de la période approuvée afin d'enregistrer un horodatage de clôture immuable. |

---

## 4. Lignes Directrices d'Audit pour les Responsables d'Entreprise

Les responsables encadrant un participant HBEPA passent d'une supervision axée sur la productivité à un audit de conformité architecturale. Plutôt que d'examiner des indicateurs de rendement, les superviseurs effectuent deux contrôles principaux :

1. **Vérification des sessions :** Réaliser un contrôle hebdomadaire garantissant que les relevés de pointage correspondent systématiquement aux intervalles d'authentification actifs auprès du fournisseur d'identité (IdP).
2. **Examen des anomalies :** Analyser les indicateurs d'audit générés automatiquement par le système (par exemple, un événement de pointage électronique sans session VPN sécurisée correspondante).

> **Norme de non-surveillance :** La surveillance vidéo continue, la capture d'écran et la géolocalisation intrusive en temps réel sont strictement interdites. La confirmation d'un accès réseau persistant satisfait pleinement aux exigences de conformité tout en respectant la dignité professionnelle du participant.

---

## 5. Isolation des Données et Exceptions de Pointage

* **Protocole de correction :** En cas d'omission technique automatisée ou d'horodatage manquant, le participant soumet une demande formelle de correction de pointage. Les administrateurs doivent examiner et approuver ces demandes dans un délai de 48 heures. Les ajustements sont conservés dans des journaux immuables afin de protéger le système contre toute modification silencieuse de l'historique.
* **Pare-feu de confidentialité des superviseurs :** Les responsables hiérarchiques directs n'ont aucune visibilité sur les dossiers cliniques, les rapports diagnostiques ou les dossiers médicaux. La gestion par l'encadrement est strictement limitée aux champs opérationnels clairs transmis par le référent santé au travail : le calendrier de suivi approuvé, les dates d'effet du programme et les limitations fonctionnelles nécessaires.
