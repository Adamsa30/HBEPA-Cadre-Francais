# Manuel Technique de la Porte 2 : Objet, Périmètre Architectural et Mandat Opérationnel

**Couche d'Autorisation de l'Aménagement, de Dispense des Quotas de Production et de Gouvernance Non-Licenciement**  
**Identifiant du document :** `TOM-G2-PURPOSE-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat fondamental de la Porte 2 :** La Porte 2 relie la validation clinique isolée (**Porte 1**) au suivi cryptographique de présence à distance (**Porte 3**) et au traitement de la paie hermétique aux données médicales (**Porte 4**). Son unique objet consiste à fixer par écrit les paramètres horaires, accorder une dispense formelle des quotas habituels de production, préserver les avantages sociaux et appliquer un **Garde-Fou Humain contre le Licenciement** — sans jamais exposer les diagnostics cliniques aux Ressources Humaines ni à l'encadrement.

---

## 1. Objet et Rôle Structurel dans l'Architecture à Trois Portes

Au sein de l'architecture de référence de l'Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA), la **Porte 2** constitue le moteur de gouvernance administrative et d'autorisation contractuelle :

1. **Dissocier la continuité de l'emploi du rendement immédiat :** La Porte 2 dispense officiellement un participant admissible des quotas habituels de production durant des blocs fixes de stabilisation de **30, 60 ou 90 jours**, tout en maintenant son statut d'effectif actif, son ancienneté, ses droits à la retraite et sa couverture santé (`Formulaire HBEPA-101`).
2. **Appliquer le pare-feu opérationnel de données :** La Porte 2 reçoit exclusivement une décision binaire plate (`{"op_verified": 1}` — `"Admissible"`) émise par le Courtier de Messagerie Sécurisé de la Porte 1 (`specification_api.md`). Les directeurs de la conformité RH et les responsables opérationnels n'accèdent jamais aux dossiers médicaux, diagnostics ni relevés scolaires (`Formulaire HBEPA-404`).
3. **Établir des frontières écrites du temps de travail :** La Porte 2 définit les plages horaires quotidiennes exactes, le fuseau horaire IANA, les temps de pause et les règles d'autorisation écrite préalable des heures supplémentaires, rattachant les systèmes de pointage à la classification transparente **`HBEPA-PRES`** (*Temps d'aménagement approuvé pour la préservation de l'emploi*).
4. **Bloquer toute rupture automatique :** La Porte 2 encadre les transitions du cycle de vie (`Formulaire HBEPA-202`) selon un **Garde-Fou strict contre le Licenciement**, garantissant que l'expiration d'un bloc ou une suspension administrative déclenche un réexamen interactif humain plutôt qu'une rupture automatique.

---

## 2. Matrice des Entrées, Sorties et Frontières de Responsabilité (Porte 2)

| Dimension | Périmètre autorisé de la Porte 2 | Strictement interdit hors périmètre |
| :--- | :--- | :--- |
| **Données entrantes (`Depuis Porte 1`)** | Balise binaire d'admissibilité (`"Admissible"` / `op_verified = 1`), durée recommandée (`30`, `60` ou `90` jours) et notes fonctionnelles non diagnostiques. | Diagnostics cliniques, certificats médicaux détaillés, antécédents de soins ou relevés scolaires (isolés dans `VLAN-40`). |
| **Configuration SIRH centrale** | Horaire écrit (`approved_start_time` / `approved_end_time`), fuseau IANA `time_zone`, `production_duties_exempt = TRUE` et addenda juridictionnel (`Formulaire HBEPA-505`). | Pénalités rétroactives de rendement, modifications unilatérales d'horaire ou réduction des avantages sociaux. |
| **Routage sortant (`Vers Portes 3 et 4`)** | Statut actif d'autorisation (`Autorisé` / `Periode_Grace_14j`), règles de plage horaire et codification de paie `HBEPA-PRES`. | Surveillance continue par webcam/GPS ou fausse certification d'accomplissement de tâches productives. |
| **Responsables de gouvernance** | **Approuve :** Directeur conformité RH \| **Consultés :** Référent Santé au travail et Sécurité IT \| **Informé :** Service de la paie. | Demandes médicales ad hoc d'un supérieur hiérarchique ou rupture décidée unilatéralement par un manager. |

---

## 3. Artefacts Associés de Mise en Œuvre de la Porte 2

* **Contrat d'admission et formulaires :** `suite_formulaires_operationnels.md` (`Formulaire HBEPA-101`, `Formulaire HBEPA-202`, `Formulaire HBEPA-505`, `Formulaire HBEPA-606`)
* **Schéma de base de données et automate :** `schema_base_donnees.sql` (`hbepa_coeur_entreprise.accommodation_profiles`) et `orchestrateur_portes_hbepa.py` (`PorteAutorisationAmenagement`)
* **Continuité et recertification :** `manuel_cycle_de_vie_porte4.md` et `protocole_recertification_porte4.md` (`TOM-2026-v1.5`)
