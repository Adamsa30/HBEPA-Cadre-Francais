# Spécification Système HBEPA : Architecture de Sécurité Réseau et d'Identité

**Référence du document :** `HBEPA-SEC-04` | **Statut :** Spécification d'architecture technique  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Objectif Technique Principal

Cette spécification établit les couches de sécurité structurelles requises pour valider de manière fiable la présence active à distance dans le cadre du modèle d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). Comme ce cadre dispense les participants des indicateurs habituels de rendement liés à l'exécution de tâches, l'architecture transfère intégralement la responsabilité vers une boucle de vérification de présence fondée sur l'infrastructure. L'objectif technique principal consiste à vérifier que les relevés de pointage proviennent exclusivement d'un salarié authentifié utilisant un appareil et un itinéraire d'accès approuvés par l'employeur, éliminant ainsi tout besoin de surveillance intrusive en temps réel.

---

## 2. Cadre de Vérification d'Identité Zero-Trust

Le système HBEPA repose sur une couche d'identité décentralisée contrôlée par un fournisseur d'identité (IdP) d'entreprise. Avant l'activation de toute séquence de pointage à distance ou de boucle de journalisation de présence, la séquence d'authentification principale doit imposer trois couches structurelles indépendantes :

* **Entrée d'authentification principale :** Identifiants utilisateur standard comprenant un nom d'utilisateur d'entreprise chiffré et des protocoles de mot de passe cryptographiques.
* **Jetons cryptographiques (MFA) :** Authentification multifacteurs (MFA) obligatoire exécutée au moyen de clés de sécurité matérielles physiques ou de jetons d'application d'authentification générés par le système.
* **Biométrie de l'appareil :** Voies d'authentification biométrique matérielle approuvées par l'employeur (facultatives) permettant de valider l'accès sans collecte centralisée de profils personnels détaillés.

---

## 3. Spécifications de Tunnelisation et de Routage Réseau Sécurisés

L'ensemble du trafic de données entrant généré par le participant doit transiter par un tunnel de réseau privé virtuel (VPN) d'entreprise isolé. Le système exige une vérification cryptographique des points de terminaison afin d'établir la persistance active de la session. Le tableau ci-dessous précise la manière dont le système traite les enregistrements de connexion conformes par rapport aux anomalies :

| Combinaison d'événements de sécurité réseau | Statut de risque structurel | Voie opérationnelle imposée |
| :--- | :--- | :--- |
| **Pointage enregistré + Persistance active d'une session VPN sécurisée et authentifiée** | **VALIDATION NORMALE** (`Statut sans alerte`) | La session se poursuit normalement ; les horodatages actifs sont transmis en continu directement aux systèmes de paie. |
| **Pointage actif existant + Déconnexion soudaine de la session VPN ou coupure du tunnel** | **DISCORDANCE TECHNIQUE** (`Alerte d'examen système`) | Déclenche un indicateur système pour examen manuel. Suspend automatiquement l'état de suivi actif sans pénaliser l'utilisateur. |
| **Pointage enregistré + Absence de jeton correspondant ou de trace de validation IdP** | **ANOMALIE D'AUTHENTIFICATION** (`Compte suspendu`) | Suspend instantanément l'accès au portail à distance. Conserve les journaux existants et alerte les administrateurs de sécurité pour examen. |

---

## 4. Journaux d'Audit Immuables et Contrôles Anti-Fraude

Afin de protéger à la fois le suivi de la paie de l'entreprise et la documentation du participant, le système de gestion des temps doit enregistrer directement tous les événements journalisés dans un référentiel d'audit inaltérable et inviolable. Les supérieurs hiérarchiques et les administrateurs sont structurellement empêchés de modifier l'historique.

Chaque entrée discrète ajoute automatiquement côté serveur une chaîne de données immuable contenant :

```text
[Identifiant salarié + Date + Horodatage à la microseconde + Type d'événement de sécurité + Code de statut d'aménagement]
```

En cas d'interruption technique, le salarié conserve une transparence totale pour soumettre des demandes formelles d'ajustement, lesquelles sont archivées de manière permanente aux côtés de l'enregistrement initial manquant.

---

## 5. Frontières Structurelles de Confidentialité et Garde-Fous Anti-Surveillance

Afin de satisfaire aux exigences strictes de protection de la vie privée demandées par les cliniques juridiques universitaires et les laboratoires d'entreprise, l'architecture réseau impose trois garde-fous définitifs :

* **5.1 Séparation des environnements :** Les dossiers médicaux, les chemins de journalisation de l'infrastructure réseau et les environnements de paie de l'entreprise doivent fonctionner dans des domaines logiques entièrement distincts. Les réseaux de paie reçoivent exclusivement les codes numériques d'aménagement validés et le total des heures requis pour l'exécution des versements.
* **5.2 Norme de non-surveillance :** En aucun cas un employeur ne peut recourir à la vidéosurveillance continue en temps réel, à la capture d'écran intrusive ou à des logiciels de suivi de frappe clavier pour remplacer les indicateurs de tâches. La persistance de la session d'identité constitue la seule confirmation objective de présence active.
* **5.3 Clause de sauvegarde en cas de défaillance de cybersécurité :** Le modèle énonce explicitement qu'une anomalie réseau non répertoriée ou une panne d'infrastructure ne doit jamais déclencher automatiquement un licenciement. Le système impose des enquêtes humaines indépendantes afin de vérifier les anomalies structurelles et d'autoriser les ajustements rétroactifs de données.
