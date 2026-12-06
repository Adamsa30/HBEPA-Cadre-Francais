# Architecture de Référence HBEPA : Manuel de la Porte 4

**Gouvernance de la Continuité et Protocole Automatisé du Cycle de Vie de Recertification**  
**Identifiant du document :** `TOM-2026-v1.5` | **Public cible :** Équipes IT d'entreprise et Opérations RH  
**Dernière mise à jour :** 4 novembre 2026 | **Classification :** Norme interne d'entreprise  
**Architecte principale :** Anna Rashae Adamina  
**Publication de référence (Zenodo DOI) :** `10.5281/zenodo.24848159` ([https://zenodo.org](https://zenodo.org))

---

## 1. Résumé Opérationnel Exécutif

Ce module établit la norme technique administrative applicable à la **Porte 4 (Gouvernance de la continuité et boucle de recertification)** au sein du modèle de référence d'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA). L'objectif principal de la Porte 4 consiste à automatiser les cycles de conformité lorsqu'une période active d'évaluation (**30, 60 ou 90 jours**) atteint son échéance statutaire. Afin de protéger la dignité du salarié et de préserver les frontières de données du réseau, l'architecture contourne toute intervention manuelle ou procédure intrusive déclenchée par un supérieur hiérarchique, en s'appuyant sur des démons réseau automatisés planifiés (*cron*) pour piloter la boucle de vérification.

> **Directive opérationnelle :** Afin de protéger la confidentialité des données personnelles et d'éliminer le stress au travail, aucun supérieur hiérarchique, responsable du personnel ou administrateur opérationnel n'est autorisé à émettre de demandes manuelles d'enquête ni à accéder aux antécédents cliniques durant un cycle de certification actif ou arrivant à expiration.

---

## 2. Diagramme du Moteur Logique de Recertification Automatisée

```text
[Bloc Actif 90 Jours] ──► (J-14 : Déclencheur Cron) ──► [Démon Synchro. Statuts]
                                                                   │
                                                     ( Jeton de messagerie mTLS 1.3 )
                                                                   ▼
[Base SIRH Centrale] ◄─── [Chaîne Binaire Seule] ◄─── [Courtier Messagerie Sécurisé]
  (État actualisé)        ('Admissible'/'Refusé')                  ▲
                                                                   │ (Requête isolée)
                                                     [Base Isolée Santé au Travail]
```

---

## 3. Séquence du Protocole d'Échange et Étapes d'Exécution

À l'approche d'une échéance du calendrier du programme, l'intergiciel de suivi du temps exécute une séquence automatisée en cinq étapes afin de préserver la continuité du maintien dans l'emploi sans interruption de service :

* **Étape 3.1 — Intersection d'échéance et déclencheur Cron :** La base de données centralisée de pointage surveille en continu le registre des blocs actifs HBEPA. Exactement **quatorze (14) jours** avant l'expiration de la période de validation clinique en cours (par exemple, un intervalle d'évaluation vérifié de 90 jours), une tâche planifiée automatisée (*cron*) s'exécute et déclenche en arrière-plan le *Status Sync Daemon*.
* **Étape 3.2 — Routage de requête sortante par jeton :** Le *Status Sync Daemon* génère un jeton transactionnel temporaire et cryptographiquement isolé sur une connexion sécurisée **Mutual TLS (`mTLS 1.3`)**. Ce jeton achemine une demande de vérification vers le **Courtier de messagerie sécurisé** situé à la frontière de conformité. La requête ne diffuse ni nom, ni donnée biométrique, ni identifiant utilisateur d'entreprise, transmettant uniquement une clé cryptographique anonymisée associée au profil cible.
* **Étape 3.3 — Recertification clinique isolée :** Le courtier de messagerie interroge la **Base de données isolée du Référent Santé au Travail**, où les données médicales fonctionnelles actualisées ou les évaluations temporaires de télésanté sont enregistrées de manière confidentielle au repos. Si un professionnel de santé agréé a soumis un formulaire de vérification mis à jour, le courtier valide l'entrée.
* **Étape 3.4 — Filtrage binaire de la charge utile et intégration :** Le courtier de messagerie applique un filtre d'**inspection approfondie des paquets (`DPI`)** à la charge utile sortante. Il supprime tout raisonnement clinique, diagnostic fonctionnel ou contexte textuel, réduisant le trafic à un indicateur binaire brut : `{"op_verified": 1}` ou `{"op_verified": 0}`. Cette charge utile est transmise directement à la **Plateforme SIRH centrale**.
* **Étape 3.5 — Actualisation d'état et période de grâce :** Si la balise prend la valeur `1` (`Admissible`), l'environnement SIRH prolonge automatiquement le code de suivi horaire pour un intervalle consécutif identique, actualisant les paramètres de maintien de session sans intervention administrative. Si la balise prend la valeur `0` ou si aucune donnée n'est présente, le système déclenche une **période de grâce administrative de 14 jours**, envoyant automatiquement un message sur le portail sécurisé du salarié afin d'inviter au téléversement d'une attestation de télésanté tout en maintenant actifs la persistance réseau et le versement de la paie.
