# Document de Travail et Note Politique Technique : Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)

**Cadre Politique Proposé et Architecture Technique de Référence pour le Maintien Inclusif dans l'Emploi**  
**Auteure :** Anna Rashae Adamina | **Version :** `1.0.1` (Édition politique épurée)  
**Date de publication :** 14 novembre 2026 | **Licence :** CC-BY-4.0 International  
**DOI Zenodo :** [`10.5281/zenodo.24218019`](https://zenodo.org/records/24848159) | **Dépôt français :** [https://github.com/Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais)

> **Portée et mention juridique :** Ce document présente une proposition indépendante de politique publique et une spécification technique de référence libre d'accès destinées à l'évaluation universitaire, juridique, d'innovation RH et législative. Il ne constitue pas un avis juridique et ne revendique pas un droit statutaire en vigueur au titre de l'*Americans with Disabilities Act* (ADA) ou du *Fair Labor Standards Act* (FLSA).

---

## 1. Résumé Exécutif et Justification Politique

Les cadres traditionnels d'aménagement du poste de travail exigent généralement des salariés handicapés qu'ils exécutent l'ensemble des tâches essentielles de production selon les indicateurs habituels de rendement. Lorsqu'une personne est confrontée à des affections chroniques sévères et fluctuantes, à des obstacles neurodéveloppementaux d'exécution des tâches ou à des barrières systémiques de transport (telles que l'impossibilité de conduire ou l'absence de transports accessibles), les structures classiques d'emploi entraînent fréquemment une rupture contrainte du contrat, la perte de la couverture santé liée à l'emploi et une exclusion économique durable.

L'**Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)** propose un modèle volontaire et vérifiable de maintien dans l'emploi qui dissocie la continuité active de la relation de travail de la production opérationnelle immédiate. Plutôt que de conduire par défaut au licenciement ou à un retrait prolongé du marché du travail, les organisations participantes maintiennent le statut d'effectif actif, l'identité professionnelle et la continuité des avantages sociaux d'un salarié admissible grâce à une présence réseau à distance vérifiée durant des périodes structurées de stabilisation.

---

## 2. Architecture de Contrôle Opérationnel en Trois Portes

Afin de répondre aux exigences de conformité des employeurs, d'audit du temps de travail et de confidentialité médicale des salariés, l'architecture de référence HBEPA applique trois portes de validation cloisonnées :

* **PORTE 1 — Validation médicale et pare-feu opérationnel de données :** La documentation clinique est examinée exclusivement par un **Référent Santé au Travail (OHL)** indépendant selon un principe strict d'information minimale. Les diagnostics sensibles et dossiers médicaux demeurent isolés derrière un pare-feu logique de données. Les services des Ressources Humaines et de la Paie reçoivent uniquement des balises binaires de routage opérationnel (`Admissible`, `Informations supplémentaires requises` ou `Non admissible`), prévenant toute divulgation clinique non autorisée.
* **PORTE 2 — Porte cryptographique de sécurité réseau :** L'intégrité de la présence à distance est vérifiée au moyen de tunnels de réseau privé virtuel (VPN) d'entreprise et de jetons d'authentification multifacteurs (MFA) configurés selon les normes **NIST SP 800-63 (AAL2)**. Les événements d'ouverture de session, de signal de présence (*heartbeat*) et de déconnexion génèrent des journaux d'audit immuables sans recourir à une surveillance continue par webcam, à l'enregistrement des frappes clavier ni à la géolocalisation GPS.
* **PORTE 3 — Porte transparente de suivi du temps de travail et de la paie :** Les plages horaires authentifiées à distance sont enregistrées dans les systèmes de pointage sous une classification dédiée de paie : *Temps d'aménagement approuvé pour la préservation de l'emploi*. La séparation entre les heures de présence et les feuilles de temps de production standard garantit une vérifiabilité transparente au regard du droit du temps de travail (FLSA) et assure que les salariés ne certifient jamais faussement l'accomplissement de tâches.

---

## 3. Cycle de Vie de Gouvernance et Responsabilité RACI

Le dispositif HBEPA fonctionne selon des **blocs d'évaluation structurés de 30, 60 ou 90 jours**. L'expiration d'une période d'aménagement n'entraîne pas un licenciement automatique ; elle déclenche obligatoirement un réexamen interactif visant à évaluer si le salarié peut reprendre des fonctions aménagées, prolonger la période de préservation ou bénéficier d'autres aménagements.

| Phase du cycle de vie | Salarié | Santé au travail (OHL) | IT / Sécurité | RH / Paie |
| :--- | :--- | :--- | :--- | :--- |
| **1. Admission et demande** | **R** — Soumet la demande et les pièces cliniques | **A / C** — Examine les critères d'admissibilité | **I** — Notifié dès l'approbation | **C** — Enregistre la demande officielle |
| **2. Validation des portes** | **C** — Complète l'enrôlement MFA | **R / A** — Émet la balise binaire de statut | **R** — Déploie le VPN et les jetons AAL2 | **I** — Reçoit uniquement le statut binaire |
| **3. Présence active** | **R** — Authentifie les plages horaires prévues | **I** — Suit l'échéancier du bloc | **R / A** — Conserve les journaux immuables | **R** — Traite les relevés horaires dédiés |
| **4. Réexamen 30/60/90 j.** | **R** — Participe au dialogue interactif | **C** — Actualise l'avis clinique | **C** — Fournit la synthèse d'audit de session | **A / R** — Documente l'issue du bloc |

**Légende :** **R** = Réalise | **A** = Approuve / Décideur final | **C** = Consulté | **I** = Informé

---

## 4. Questions d'Évaluation Législative et de Recherche

Afin de soutenir l'examen interdisciplinaire mené par les cliniques juridiques, les économistes du travail et les décideurs publics, le dépôt HBEPA invite à une analyse approfondie dans quatre domaines de recherche ouverts :

* **Alignement statutaire sur le temps de travail :** Comment les autorités nationales et régionales du travail peuvent codifier les plages d'aménagement fondées sur la présence dans les règles de temps indemnisable (FLSA) sans créer d'incertitude réglementaire pour les employeurs volontaires.
* **Modélisation des crédits d'impôt et incitations pilotes :** Évaluation de crédits d'impôt ciblés ou de subventions au maintien dans l'emploi destinés à financer des blocs pilotes HBEPA de 30 à 90 jours pour les petites et moyennes entreprises.
* **Indicateurs d'obstacles liés au transport :** Évaluation d'indicateurs objectifs d'exclusion systémique de mobilité — notamment l'absence de permis de conduire, l'absence d'historique de formation à la conduite et les lacunes des transports adaptés — comme critères complémentaires d'admissibilité.
* **Garde-fous anti-fraude et d'audit :** Équilibre entre la vérification cryptographique des sessions (signaux MFA/VPN) et la protection stricte de la dignité et de la vie privée du salarié.

---

### Citation Recommandée (Norme APA 7e édition)
> Adamina, A. R. (2026). *Home-Based Employment Preservation Accommodation (HBEPA): A Proposed Policy Framework and Technical Reference Architecture* (Version 1.0.1). Zenodo. https://doi.org

**Artefacts Techniques Libres d'Accès (Prototypes Python, Schémas et Manuels) :**  
Disponibles sur [https://github.com/Adamsa30/HBEPA-Cadre-Francais](https://github.com/Adamsa30/HBEPA-Cadre-Francais)
