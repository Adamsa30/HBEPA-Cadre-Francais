# Résumé Académique et Notice de Citation Scientifique

**Titre :** Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Dissocier la Continuité Professionnelle de la Production Immédiate par une Architecture à Trois Portes Respectueuse de la Vie Privée  
**Auteure :** Anna Rashae Adamina (Avon, Indiana, États-Unis)  
**Classification :** Proposition de politique publique • Droit comparé du handicap et du travail • Architecture cryptographique IAM  
**Série DOI Zenodo :** [`10.5281/zenodo.24848159`](https://zenodo.org) (édition française) | [`10.5281/zenodo.24776986`](https://doi.org) (`v7.0`) | Concept : `24218017`  
**Licence :** CC-BY-4.0 International

---

## 1. Résumé (Abstract)

Les cadres juridiques traditionnels d'aménagement du poste de travail — notamment le titre I de l'*Americans with Disabilities Act* (ADA) aux États-Unis et l'*Equality Act 2010* au Royaume-Uni — opèrent principalement en modifiant les modalités selon lesquelles un salarié exécute les fonctions essentielles de production d'un emploi actif. Lorsqu'un travailleur est confronté à des affections chroniques sévères et fluctuantes, à des obstacles neurodéveloppementaux d'exécution des tâches ou à des déficits systémiques de transport (tels que l'absence permanente de permis de conduire et de formation à la conduite), les modèles statutaires et organisationnels actuels conduisent fréquemment à une rupture contrainte du contrat de travail, à la perte de la couverture santé liée à l'emploi et à une exclusion économique durable.

Cette contribution présente l'**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)**, un modèle volontaire et vérifiable de maintien dans l'emploi ainsi qu'une architecture technique de référence qui dissocient la continuité formelle de la relation de travail du rendement opérationnel immédiat durant des périodes fixes de stabilisation de **30, 60 ou 90 jours**. Afin de concilier simultanément la conformité du temps de travail, l'audit anti-fraude et le secret médical, le cadre HBEPA met en œuvre une **Architecture de Contrôle Opérationnel à Trois Portes** cloisonnées :

1. **Porte 1 (Validation médicale et pare-feu opérationnel de données) :** Isole les attestations cliniques et les relevés scolaires d'éducation à la conduite au sein d'un coffre-fort de santé au travail (`RGPD Art. 5(1)(c)` / `HIPAA`), n'acheminant vers les RH que des balises binaires (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`) filtrées par inspection approfondie des paquets (`DPI`).
2. **Porte 2 (Autorisation de l'aménagement et dispense de production) :** Établit par écrit les horaires, règles de rémunération, continuité des avantages sociaux et dispense explicite des quotas de production, tout en liant l'employeur à un **Garde-Fou Humain contre le Licenciement** à l'échéance de chaque bloc.
3. **Porte 3 (Sécurité cryptographique réseau et suivi du temps de travail) :** Vérifie l'intégrité de la présence à distance par authentification matérielle **NIST SP 800-63 (AAL2/AAL3)** (`FIDO2` / `MFA`) et tunnel `VPN` d'entreprise chiffré — en interdisant toute surveillance continue par webcam ou géolocalisation GPS — tout en comptabilisant les heures sous la désignation transparente *Temps d'aménagement approuvé pour la préservation de l'emploi* (`HBEPA-PRES`) afin d'éviter toute fausse certification de travail.

---

## 2. Mots-Clés

`Politiques de l'emploi et du handicap` • `Maintien dans l'emploi` • `Aménagements raisonnables` • `Indemnisation fondée sur la présence` • `Droit du travail (FLSA / ADA)` • `Architecture Zero-Trust` • `NIST SP 800-63` • `Ségrégation des données médicales` • `Minimisation des données (RGPD)`

---

## 3. Citations Académiques Normalisées

### Norme APA (7e édition)
> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 7.0). Zenodo. https://doi.org

### Citation Juridique Comparative
> Anna Rashae Adamina, *Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Cadre Politique Proposé et Architecture Technique de Référence* (Dossier Zenodo DOI `10.5281/zenodo.24848159` & v7.0 `10.5281/zenodo.24776986`, 2026).

### Notice BibTeX
```bibtex
@techreport{adamina2026hbepa_fr,
  author       = {Adamina, Anna Rashae},
  title        = {{Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA) : Cadre Politique Proposé et Architecture Technique de Référence}},
  year         = {2026},
  version      = {7.0},
  publisher    = {Zenodo},
  doi          = {10.5281/zenodo.24848159},
  url          = {https://zenodo.org}
}
```
