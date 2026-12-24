## Architecture et flux de données HBEPA

```text
[ PARTICIPANT ] (Environnement domestique du salarié)
      |
      | 1. Initier la connexion (mTLS 1.3)
      v
+-------------------------------------------------------------+

|         PASSERELLE DE SÉCURITÉ / PÉRIPHÉRIE ENTREPRISE      |
|                                                             |
|  +-----------------------+       +-----------------------+  |
|  | Tunnel VPN sécurisé   | ----> | Fournisseur           |  |
|  | d'entreprise (AES)    |  2.   | d'identité (IdP)      |  |
|  +-----------------------+  MFA  +-----------------------+  |
+------------|---------------------------------|--------------+

             | 3. Journalisation session       | 3. Journalisation auth.
             v                                 v
+-------------------------------------------------------------+

|            ARCHITECTURE CENTRALE ET JOURNALISATION          |
|                                                             |
|  +-------------------------------------------------------+  |
|  | Piste d'audit SIEM immuable (Stockage WORM)           |  |
|  +-------------------------------------------------------+  |
|                         ^                                   |
|                         | 4. Synchroniser la télémétrie     |
|                         |    (Anomalies signalées)          |
|                         v                                   |
|  +-------------------------------------------------------+  |
|  | Intergiciel de pointage personnalisé HBEPA            |  |
|  +-------------------------------------------------------+  |
+-----------------------------|-------------------------------+
                              |
                              | 5. Transmettre les heures de présence
                              |    (Code d'aménagement uniquement)
                              v
+-------------------------------------------------------------+

|            UNITÉS OPÉRATIONNELLES DE L'ENTREPRISE           |
|                                                             |
|  +-----------------------+       +-----------------------+  |
|  | Plateforme SIRH       |       | Service de la         |  |
|  | (Gestion des statuts) |       | paie                  |  |
|  +-----------------------+       +-----------------------+  |
+-----------------------------^-------------------------------+
                              |
                              | 7. Vérifier l'éligibilité
                              v
+-------------------------------------------------------------+

|             FRONTIÈRE CLINIQUE ET DE CONFORMITÉ             |
|                                                             |
|  +-------------------------------------------------------+  |
|  | Courtier de messagerie sécurisé                       |  |
|  | (Charge utile sortante : CHAÎNE BINAIRE UNIQUEMENT)   |  |
|  +-------------------------------------------------------+  |
|                         ^                                   |
|                         | 6. Vérifier le statut             |
|                         |    ('Admissible' / 'Refusé')      |
|                         v                                   |
|  +-------------------------------------------------------+  |
|  | Base de données isolée de santé au travail            |  |
|  | (Données de santé / Diagnostics médicaux au repos)    |  |
|  +-------------------------------------------------------+  |
+-------------------------------------------------------------+
```

### Opérations d'interface système étape par étape

1. **Entrée sécurisée en périphérie :** Le participant initie une session via TLS mutuel (`mTLS 1.3`) afin d'établir une voie réseau sécurisée vers l'entreprise.
2. **Vérification d'identité NIST AAL2 :** La requête est transmise directement au fournisseur d'identité (`IdP`). Le salarié valide une authentification multifacteurs (`MFA`) à l'aide de clés matérielles cryptographiques ou de jetons logiciels.
3. **Cartographie de persistance de session :** Après validation, le tunnel VPN sécurisé et l'IdP transmettent en continu les journaux d'authentification et de session vers la piste d'audit SIEM immuable (`Stockage WORM`).
4. **Rapprochement télémétrique :** L'intergiciel de pointage personnalisé HBEPA compare en continu la télémétrie de session active avec la piste d'audit SIEM et signale automatiquement toute incohérence.
5. **Transmission cloisonnée du temps de présence :** Les heures de présence vérifiées sont transmises à la plateforme SIRH et au service de la paie avec la mention exclusive `Code d'aménagement uniquement`, évitant toute confusion avec une production ordinaire.
6. **Validation clinique isolée :** Les données de santé protégées et les diagnostics médicaux fonctionnels demeurent strictement isolés dans la base de données de santé au travail, aboutissant uniquement à un statut `'Admissible'` ou `'Refusé'`.
7. **Requête d'éligibilité sans données médicales :** Lorsque le SIRH interroge l'éligibilité d'un participant, le courtier de messagerie sécurisé applique une frontière stricte en ne renvoyant que la valeur binaire, sans jamais exposer les dossiers médicaux.
