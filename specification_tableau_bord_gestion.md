# Spécification du Tableau de Bord de Gestion et de Conformité RH — Cadre HBEPA

**Matrice de Visibilité par Rôle (RBAC), Indicateurs Abstraits de Présence et Garde-Fous d'Interface Anti-Surveillance**  
**Identifiant du document :** `UI-SPEC-MGMT-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de confidentialité et de cécité hiérarchique de l'interface :** Le tableau de bord de gestion HBEPA est conçu selon le principe de **protection de la vie privée dès la conception (*Privacy-by-Design*)**. Les responsables hiérarchiques et directeurs de la conformité RH visualisent uniquement des états abstraits de respect des horaires (`AUTHENTIFIÉ`, `ABSENT / INACTIF`, `PERIODE_DE_GRACE`, `HORS LIGNE`) ainsi que les échéances de réexamen à 30/60/90 jours. **Les flux webcam, l'audio microphone, la télémétrie clavier/souris, les cartes GPS, les diagnostics cliniques et tout bouton de licenciement automatique sont architecturalement exclus de l'interface.**

---

## 1. Matrice de Visibilité par Contrôle d'Accès Basé sur les Rôles (RBAC)

| Module / Composant du tableau de bord | Supérieur hiérarchique | Directeur conformité RH | Service Paie (`HBEPA-PRES`) | Référent Santé au Travail (`VLAN-40`) |
| :--- | :---: | :---: | :---: | :---: |
| **Statut abstrait de présence de poste** (`AUTHENTIFIÉ` / `HORS LIGNE`) | **Lecture seule** | **Lecture seule** | **Lecture seule** | Aucun accès |
| **Décompte des contrôles à 30 / 60 / 90 jours (`Formulaire HBEPA-202`)** | **Lecture seule** (Dates seules) | **Interactif complet** | Aucun accès | **File de recertification** |
| **Heures vérifiées `HBEPA-PRES` et empreintes de lots de paie** | Aucun accès | **Lecture seule** | **Rapprochement complet** | Aucun accès |
| **Alertes d'anomalie de session et maintien (`Formulaire HBEPA-SEC-01`)** | Aucun accès | **Examen et validation** | **Statut maintien (Lecture seule)** | Aucun accès |
| **Attestations cliniques et relevés scolaires (`Formulaire HBEPA-404`)** | **BLOQUÉ (Zéro accès)** | **BLOQUÉ (Balise binaire seule)** | **BLOQUÉ (Zéro accès)** | **Accès complet coffre HSM** |

---

## 2. Composants Autorisés et Modèles d'Interface Interdits

### A. Composants Autorisés du Tableau de Bord (Portail SIRH `VLAN-20`)
1. **Carte de synthèse de présence :** Affiche la plage horaire convenue (`approved_start_time` – `approved_end_time`), le fuseau horaire IANA et l'état cryptographique abstrait de session (`FIDO2 / AAL2 Vérifié`, `Caméra/Micro matériellement désactivés`).
2. **Suivi des jalons du cycle de vie (`Formulaire HBEPA-202`) :** Met en évidence les prochaines échéances à **30 jours**, **60 jours** et **90 jours** et affiche un indicateur `Période de grâce de 14 jours active` (`TOM-2026-v1.5`) lorsqu'une recertification automatisée `J-14` est en cours.
3. **Volet de dialogue interactif et de recours (`Formulaire HBEPA-202` / `HBEPA-606`) :** Accompagne les directeurs de la conformité RH dans le choix des parcours humains de transition (`Parcours A` à `Parcours D`) et consigne les notes non diagnostiques du dialogue interactif.
4. **Badge de vérification d'audit immuable (`SHA-256`) :** Indique en temps réel l'intégrité de la chaîne WORM (`Intégrité de la chaîne vérifiée : True`) sans exposer aucune clé clinique.

### B. Éléments Strictement Interdits dans l'Interface (Exclusion Codée en Dur)
* **Aucun bouton de licenciement :** L'interface ne comporte **aucune** commande de rupture en un clic ni de fin automatique de contrat à l'expiration d'un bloc ou lors d'un écart de connexion.
* **Aucun panneau de télémétrie intrusive :** Les miniatures d'écran, fenêtres de contrôle par webcam, graphiques de frappes clavier, cartes d'inactivité souris et marqueurs de localisation GPS/Wi-Fi sont strictement interdits.
* **Aucun tableau de quotas de productivité :** En vertu de `production_duties_exempt = TRUE` (`schema_base_donnees.sql`), les profils participants excluent tout classement de rendement ou alerte de déficit de production.
