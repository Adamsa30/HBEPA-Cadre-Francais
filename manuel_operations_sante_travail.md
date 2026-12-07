# Manuel des Opérations du Référent Santé au Travail (OHL) — Porte 1

**Procédures Opérationnelles Normalisées pour l'Admission Clinique Cloisonnée, l'Examen Minimal, la Vérification des Relevés et le Routage Binaire**  
**Identifiant du document :** `SOP-OHL-G1-v1.0` | **Architecte principale :** Anna Rashae Adamina  
**Série DOI Zenodo :** `10.5281/zenodo.24848159` (édition française) | `10.5281/zenodo.24776986` (`v7.0`) | Concept : `24218017`

> **Mandat de ségrégation clinique et de confidentialité :** Le **Référent Santé au Travail (`OHL`)** agit comme un pare-feu clinique indépendant au sein du **`VLAN-40` (`hbepa_coffre_clinique`)**. Conformément au `RGPD Art. 5(1)(c)` et aux règles `HIPAA (45 C.F.R. Parties 160 et 164)`, le personnel médical **ne doit jamais transmettre de dossiers médicaux bruts, de diagnostics précis, de traitements ni de relevés scolaires aux Ressources Humaines, aux supérieurs hiérarchiques ou à la Paie**. Toute communication sortante est strictement limitée aux balises binaires émises via le Courtier de Messagerie Sécurisé `DPI` (`specification_api.md`).

---

## 1. Flux d'Admission et d'Examen Clinique de la Porte 1

1. **Vérifier l'autorisation limitée (`formulaire_autorisation_isolation_donnees_hipaa.md`) :** Confirmer que le demandeur a signé un consentement limité valide et non révoqué autorisant le réseau de soins traitant à transmettre uniquement les pièces strictement nécessaires au coffre isolé du Référent Santé au Travail.
2. **Appliquer le filtrage d'information minimale (`Formulaire HBEPA-404`) :** Extraire uniquement les indicateurs fonctionnels de restriction professionnelle ou de déplacement selon les trois domaines HBEPA :
   * *Exécution des tâches habituelles :* Incapacité à soutenir les quotas ordinaires de production fondés sur des indicateurs.
   * *Obstacle de transport / déplacement :* Incapacité médicale de conduire un véhicule en sécurité ou d'utiliser les transports classiques.
   * *Capacité de présence à distance :* Aptitude clinique à maintenir les horodatages électroniques planifiés de connexion/déconnexion depuis le domicile.
   *(Si un établissement médical transmet par erreur un dossier complet, masquer ou isoler immédiatement les pièces excédentaires.)*
3. **Vérifier le relevé scolaire d'éducation à la conduite (Critère complémentaire) :** Lors de l'évaluation d'une exclusion durable de mobilité, vérifier le relevé d'études secondaires confirmant l'absence de formation officielle à la conduite, conserver son empreinte chiffrée dans `hbepa_coffre_clinique.clinical_submissions` et ne jamais le transmettre aux RH.
4. **Déterminer la durée du bloc de stabilisation :** Consigner l'intervalle recommandé (**30**, **60** ou **90 jours**) selon les perspectives cliniques de stabilisation.

---

## 2. Matrice de Routage Binaire Sortant (Courtier `DPI`)

| Résultat de l'examen clinique | Chaîne binaire sortante (`Vers SIRH Porte 2`) | Balise `op_verified` | Effet opérationnel |
| :--- | :--- | :---: | :--- |
| **Validation clinique complète** | `"Admissible"` | `1` | Autorise la conformité RH (`Porte 2`) à signer le `Formulaire HBEPA-101` et déployer l'accès VPN/MFA (`Porte 3`). |
| **Formulaire incomplet / Consentement manquant** | `"Informations supplémentaires requises"` | `0` | Place le dossier en attente bienveillante ; envoie une notification confidentielle sur le portail du participant (aucune mesure défavorable). |
| **Critères fonctionnels ou de présence non remplis** | `"Non admissible"` | `0` | Oriente le demandeur vers le dialogue interactif standard d'aménagement (`Formulaire HBEPA-202` / droit de recours `Formulaire HBEPA-606`). |

---

## 3. Recertification Automatisée à `J-14` et Conservation Cryptographique (`TOM-2026-v1.5`)

* **Boucle de recertification sans intervention manuelle :** Lorsque le **Status Sync Daemon** de la Porte 4 (`demon_recertification_porte4.md`) transmet un jeton `mTLS 1.3` anonymisé à `J-14`, le Référent Santé au Travail examine l'attestation actualisée (`Formulaire HBEPA-404`) au sein du `VLAN-40` et actualise le statut binaire avant l'échéance.
* **Gestion de la révocation ou d'une hospitalisation :** Si un participant révoque son autorisation médicale ou subit une hospitalisation aiguë (`EMERGENCY_RECOVERY.md`), le Référent suspend le traitement clinique et informe les RH par un indicateur non diagnostique afin de maintenir actif le **Garde-Fou contre le Licenciement**.
* **Effacement cryptographique HSM (`cron_nettoyage_base_donnees.py`) :** À l'expiration des délais légaux de conservation (`retention_expires_utc`), les entrées du coffre sont définitivement purgées par destruction de la clé HSM (`EFFACE_CRYPTOGRAPHIQUEMENT_CLE_HSM_DETRUITE`).
