# Modèles de Notifications du Portail Sécurisé et Hors Bande — Cadre HBEPA

**Alertes Participants Respectueuses de la Vie Privée, Rappels de Recertification à `J-14` et Avis Non Punitifs d'Anomalie**  
**Identifiant du document :** `NOTIF-PORTAL-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de confidentialité et de bienveillance des notifications :** Les courriels et SMS externes servent uniquement de notifications neutres invitant le destinataire à se connecter au **Portail Sécurisé des Participants HBEPA** (`NIST SP 800-63 AAL2`). **Les notifications ne doivent jamais contenir de diagnostics cliniques, de termes médicaux, de pression hiérarchique ni de menace de licenciement automatique.**

---

## 1. Matrice des Déclencheurs Automatisés de Notification

| Événement déclencheur | Système émetteur | Destinataire(s) | Canal d'envoi | Garde-fou de confidentialité et de ton |
| :--- | :--- | :--- | :--- | :--- |
| **1. Activation du bloc Porte 2 (`Formulaire HBEPA-101`)** | SIRH Central (`VLAN-20`) | Participant | Portail chiffré + Courriel neutre | Confirme la date de début, la plage horaire, le fuseau IANA, le code `HBEPA-PRES` et le suivi du kit `FIDO2` ; zéro détail clinique. |
| **2. Rappel de recertification à `J-14` (`TOM-2026-v1.5`)** | Status Sync Daemon (`Porte 4`) | Participant + Coffre OHL (`VLAN-40`) | Notification portail chiffré | Invite le participant à déposer son attestation actualisée (`Formulaire HBEPA-404`) dans le `VLAN-40` avant l'échéance. |
| **3. Activation de la `Période de grâce de 14 jours`** | `cron_nettoyage_base_donnees.py` | Participant + Conformité RH | Avis portail chiffré | Confirme que la persistance réseau et la **paie `HBEPA-PRES` demeurent actives à 100 %** durant la grâce administrative. |
| **4. Écart de session ou panne (`Formulaire HBEPA-SEC-01`)** | Intergiciel pointage (`Porte 3`) | Participant + Conformité RH | Portail chiffré + SMS hors bande | Avis bienveillant confirmant le placement en **Maintien Administratif (`HBEPA-PRES` préservé)** pour régularisation `Formulaire HBEPA-303`. |
| **5. Réexamen interactif 30 / 60 / 90 j. (`Formulaire HBEPA-202`)** | Conformité RH (`Porte 2`) | Participant | Calendrier portail chiffré | Planifie le dialogue interactif humain et rappelle le droit de recours interne sous 15 jours ouvrés (`Formulaire HBEPA-606`). |

---

## 2. Modèles Normalisés de Messages sur le Portail Participant

### Modèle A : Avis d'Échéance de Recertification à `J-14` (`TOM-2026-v1.5`)
> **Objet :** Information : Prochain jalon de contrôle de votre période d'aménagement (J-14)  
> **Message du portail :** Votre période actuelle d'Aménagement pour la Préservation de l'Emploi à Domicile (`HBEPA`) atteindra son échéance programmée dans **14 jours** (`[JJ/MM/AAAA]`). Si vous souhaitez prolonger votre période d'aménagement, veuillez téléverser une attestation minimale actualisée (`Formulaire HBEPA-404`) directement dans votre coffre sécurisé de **Santé au Travail**. Votre contrat de travail, vos avantages sociaux et votre rémunération `HBEPA-PRES` demeurent intégralement protégés tout au long de cet examen.

### Modèle B : Confirmation de la `Période de Grâce Administrative de 14 Jours`
> **Objet :** Continuité de service : Période de grâce administrative de 14 jours active  
> **Message du portail :** Votre période d'aménagement est entrée dans une **période de grâce administrative de 14 jours** jusqu'au `[JJ/MM/AAAA]` dans l'attente de votre attestation actualisée (`Formulaire HBEPA-404`). **Votre accès réseau à distance et le versement de votre paie `HBEPA-PRES` demeurent actifs sans aucune interruption.** Vous pouvez déposer votre attestation de télésanté sur le portail Santé au Travail dès que possible ou contacter la conformité RH pour planifier un échange interactif (`Formulaire HBEPA-202`).

### Modèle C : Avis Non Punitif d'Écart Technique de Session (`Formulaire HBEPA-303` / `SEC-01`)
> **Objet :** Suivi du pointage : Plage horaire placée en maintien administratif protecteur  
> **Message du portail :** Notre système a détecté une session VPN/MFA incomplète ou interrompue le `[JJ/MM/AAAA]`. **Aucune mesure défavorable n'a été prise et votre rémunération `HBEPA-PRES` est intégralement préservée.** En cas de coupure Internet, d'électricité ou d'incident matériel, veuillez indiquer vos heures réelles de début et de fin via le `Formulaire HBEPA-303` afin que le service de la paie procède au rapprochement à l'échéance normale.
