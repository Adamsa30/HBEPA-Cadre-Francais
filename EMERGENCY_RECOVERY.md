# Plan de Reprise d'Activité, Continuité Opérationnelle et Gestion Non Punitive des Incidents — Cadre HBEPA

**Manuel Technique de Continuité en Cas de Panne VPN/IdP, Défaillance Matérielle, Isolation du Coffre-Fort Clinique et Protection du Participant**  
**Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat fondamental de continuité et de non-pénalisation :** Les pannes système, coupures résidentielles d'électricité ou d'accès Internet, pertes de jetons matériels MFA ou hospitalisations médicales d'urgence **ne peuvent jamais entraîner une qualification automatique de fraude, une retenue de salaire ni une rupture du contrat de travail**. Toutes les procédures de reprise préservent intégralement l'historique de paie `HBEPA-PRES` et maintiennent l'isolation stricte de la Porte 1.

---

## 1. Matrice de Gravité des Incidents et de Réponse de Continuité

| Scénario d'incident | RTO cible | Confinement immédiat et protection du participant | Instrument de reprise et d'audit |
| :--- | :---: | :--- | :--- |
| **Niveau 1 : Panne de la passerelle VPN d'entreprise ou du service IdP / MFA** | `< 2 heures` | Basculer les postes vers le concentrateur VPN secondaire ; placer la plage horaire concernée en **maintien administratif (`HBEPA-PRES` préservé)** afin qu'aucun participant ne soit pénalisé par une panne d'infrastructure. | Consigner la panne sur le **`Formulaire HBEPA-SEC-01`** ; régulariser les pointages via le **`Formulaire HBEPA-303`**. |
| **Niveau 2 : Coupure Internet/électricité à domicile ou panne matérielle** | `< 24 heures` | Le participant informe la conformité RH ou le support IT par téléphone/SMS vérifié ; expédition d'un poste préconfiguré ou d'une clé matérielle `FIDO2` avec enlèvement prépayé à domicile (aucun déplacement requis). | Émettre le matériel de remplacement via le **`Formulaire HBEPA-EQP-01`** ; régulariser les heures via le **`Formulaire HBEPA-303`**. |
| **Niveau 3 : Compromission présumée d'identifiants ou anomalie de session** | `< 1 heure` | Révoquer immédiatement les jetons actifs OIDC/VPN tout en maintenant actif le statut d'aménagement HBEPA ; verrouiller les relevés horaires historiques en mode lecture seule (`WORM`). | Exécuter le confinement en 6 étapes sur le **`Formulaire HBEPA-SEC-01`** ; renouveler les clés `FIDO2` / MFA. |
| **Niveau 4 : Rechute clinique aiguë ou hospitalisation durant un bloc actif** | Immédiat | Suspendre l'obligation quotidienne de pointage sans pénalité d'assiduité ; acheminer toutes les informations cliniques exclusivement vers le coffre-fort isolé du **Référent Santé au Travail**. | Engager un réexamen interactif bienveillant (**`Formulaire HBEPA-202`**) et une recertification minimale (**`Formulaire HBEPA-404`**). |
| **Niveau 5 : Violation présumée des frontières de données ou de confidentialité** | `< 1 heure` | Couper immédiatement le flux API ou base de données non autorisé ; isoler les journaux concernés ; préserver la piste d'audit immuable `WORM` et alerter la Santé au travail et la conformité juridique. | Déclencher la notification légale (`HIPAA` / `RGPD` / `Ind. Code § 24-4.9`) et les droits de recours (**`Formulaire HBEPA-606`**). |

---

## 2. Procédures Détaillées de Continuité et de Reprise

### A. Vérification Hors Bande des Présences lors des Pannes d'Infrastructure
Lorsque le VPN principal d'entreprise ou le portail de pointage est indisponible en raison d'une maintenance ou d'une coupure réseau régionale :
1. **Interdiction de modifier l'historique :** Les administrateurs ont l'interdiction stricte de supprimer ou d'écraser silencieusement des enregistrements partiels de pointage.
2. **Pointage hors bande :** Le participant consigne ses heures de début et de fin de poste via un ticket support IT vérifié, un appel/SMS confirmé ou un journal horodaté hors ligne.
3. **Rapprochement immuable de paie :** Dès le rétablissement de la connexion, la conformité RH et la sécurité réseau valident la fenêtre d'interruption et ajoutent une régularisation traçable via le **`Formulaire HBEPA-303`** afin que la rémunération `HBEPA-PRES` soit versée à l'échéance prévue.

### B. Remplacement du Matériel et des Jetons MFA sans Déplacement (`Formulaire HBEPA-EQP-01`)
Les participants HBEPA pouvant être confrontés à d'importants obstacles de mobilité ou de transport :
* **Aucun déplacement en point de dépôt :** Il ne peut jamais être demandé à un participant de conduire ou de se déplacer vers un bureau ou un point relais pour échanger un équipement défectueux.
* **Échange par coursier à domicile :** La gestion des actifs IT expédie un poste préconfiguré ou une clé de sécurité `FIDO2` de remplacement directement au domicile vérifié du participant, accompagné d'un colis de retour prépayé avec enlèvement programmé à domicile.

### C. Isolation du Coffre-Fort Clinique et Période de Grâce (`TOM-2026-v1.5`)
* **Reprise après sinistre cloisonnée :** Les sauvegardes de la **Base de données isolée du Référent Santé au Travail** doivent demeurer chiffrées au repos dans un coffre-fort clinique dédié, sans jamais être mélangées aux sauvegardes générales du SIRH ou de l'infrastructure IT.
* **Période de grâce administrative de 14 jours :** Si la boucle automatisée de recertification à `J-14` rencontre un délai de rendez-vous médical ou une hospitalisation d'urgence, le système maintient actives la persistance réseau et la continuité de la paie pendant une **période de grâce de 14 jours** dans l'attente de l'attestation minimale actualisée (`Formulaire HBEPA-404`).

---

## 3. Maintien Obligatoire du Contrat et Garanties de Recours

Durant toute procédure de reprise d'urgence, d'enquête technique ou de réexamen médical :
1. **Blocage de toute rupture automatique :** Les systèmes SIRH et Paie appliquent un verrouillage programmatique empêchant tout licenciement automatisé.
2. **Transparence d'audit en lecture seule :** Le participant conserve le droit d'obtenir une copie en lecture seule de l'ensemble des journaux de pointage, de connexion VPN et d'incidents utilisés lors de l'examen.
3. **Garantie de recours indépendant (`Formulaire HBEPA-606`) :** Toute décision contestée dans le cadre d'une reprise d'incident peut faire l'objet d'un recours auprès d'un responsable indépendant dans un délai de **15 jours ouvrés**, sans aucune mesure de rétorsion.
