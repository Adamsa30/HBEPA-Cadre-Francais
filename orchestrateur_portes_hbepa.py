"""
orchestrateur_portes_hbepa.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Orchestrateur de Flux Opérationnel et de Conformité des Portes de Validation

Implémentation de référence fondée sur la Spécification des Opérations Techniques HBEPA.
Applique une séparation logique stricte entre la Validation Médicale, l'Autorisation
de l'Aménagement, la Sécurité Réseau / Pointage et l'Intégration Paie.

Note : Ce prototype logiciel modélise un cadre politique proposé à des fins de recherche
universitaire, juridique, RH et législative. Il ne crée pas un droit légal en vigueur.
"""

from dataclasses import dataclass, field
from datetime import datetime, timezone
from enum import Enum
from typing import Dict, List, Optional
import hashlib
import json
import uuid


class StatutAdmissibiliteMedicale(Enum):
    ADMISSIBLE = "Admissible"
    INFOS_SUPPLEMENTAIRES_REQUISES = "Informations supplémentaires requises"
    NON_ADMISSIBLE = "Non admissible"


class StatutAmenagement(Enum):
    EN_ATTENTE_MEDICALE = "En attente de validation médicale"
    AUTORISE = "Autorisé"
    EN_PAUSE_ANOMALIE = "En pause - Anomalie de sécurité ou de session"
    EXPIRE_EXAMEN = "Expiré - En attente d'examen interactif"
    TERMINE = "Terminé"


class CodeClassificationTemps(Enum):
    TEMPS_HBEPA_APPROUVE = "Temps d'aménagement approuvé pour la préservation de l'emploi"
    TRAVAIL_PRODUCTIF = "Travail productif accompli"
    PAUSE_REPAS_REPOS = "Période de repas ou de repos"
    ABSENCE_NON_APPROUVEE = "Absence non approuvée"


@dataclass
class EvenementAudit:
    id_evenement: str
    horodatage_utc: str
    porte: str
    role_acteur: str
    identifiant_salarie: str
    action: str
    details: Dict[str, str]
    empreinte_precedente: str
    empreinte_evenement: str = ""

    def __post_init__(self):
        charge = json.dumps({
            "id_evenement": self.id_evenement,
            "horodatage_utc": self.horodatage_utc,
            "porte": self.porte,
            "role_acteur": self.role_acteur,
            "identifiant_salarie": self.identifiant_salarie,
            "action": self.action,
            "details": self.details,
            "empreinte_precedente": self.empreinte_precedente,
        }, sort_keys=True)
        self.empreinte_evenement = hashlib.sha256(charge.encode("utf-8")).hexdigest()


class JournalAuditImmuable:
    """Journal d'audit inviolable en ajout seul pour la conformité HBEPA."""

    def __init__(self):
        self._evenements: List[EvenementAudit] = []

    def enregistrer(
        self, porte: str, role_acteur: str, identifiant_salarie: str, action: str, details: Dict[str, str]
    ) -> EvenementAudit:
        empreinte_prec = self._evenements[-1].empreinte_evenement if self._evenements else "0" * 64
        evenement = EvenementAudit(
            id_evenement=str(uuid.uuid4()),
            horodatage_utc=datetime.now(timezone.utc).isoformat(),
            porte=porte,
            role_acteur=role_acteur,
            identifiant_salarie=identifiant_salarie,
            action=action,
            details=details,
            empreinte_precedente=empreinte_prec,
        )
        self._evenements.append(evenement)
        return evenement

    def verifier_integrite(self) -> bool:
        empreinte_prec = "0" * 64
        for ev in self._evenements:
            if ev.empreinte_precedente != empreinte_prec:
                return False
            charge_attendue = json.dumps({
                "id_evenement": ev.id_evenement,
                "horodatage_utc": ev.horodatage_utc,
                "porte": ev.porte,
                "role_acteur": ev.role_acteur,
                "identifiant_salarie": ev.identifiant_salarie,
                "action": ev.action,
                "details": ev.details,
                "empreinte_precedente": ev.empreinte_precedente,
            }, sort_keys=True)
            if hashlib.sha256(charge_attendue.encode("utf-8")).hexdigest() != ev.empreinte_evenement:
                return False
            empreinte_prec = ev.empreinte_evenement
        return True

    @property
    def evenements(self) -> List[EvenementAudit]:
        return list(self._evenements)


@dataclass
class DossierClinique:
    """Conservé strictement dans l'environnement isolé de santé au travail."""
    identifiant_salarie: str
    affection_admissible: bool
    resume_limitations_fonctionnelles: str
    duree_prevue_jours: int
    certification_professionnelle_verifiee: bool
    education_conduite_suivie: bool
    soumis_le_utc: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class PorteValidationMedicale:
    """
    Porte 1 : Environnement isolé de validation médicale et d'admissibilité.
    Applique le principe d'information minimale et le routage binaire.
    """

    def __init__(self, journal_audit: JournalAuditImmuable):
        self._dossiers_medicaux_isoles: Dict[str, DossierClinique] = {}
        self._decisions_binaires: Dict[str, StatutAdmissibiliteMedicale] = {}
        self._journal_audit = journal_audit

    def evaluer_dossier(self, dossier: DossierClinique) -> StatutAdmissibiliteMedicale:
        self._dossiers_medicaux_isoles[dossier.identifiant_salarie] = dossier

        if not dossier.certification_professionnelle_verifiee:
            statut = StatutAdmissibiliteMedicale.INFOS_SUPPLEMENTAIRES_REQUISES
        elif dossier.affection_admissible and not dossier.education_conduite_suivie:
            statut = StatutAdmissibiliteMedicale.ADMISSIBLE
        else:
            statut = StatutAdmissibiliteMedicale.NON_ADMISSIBLE

        self._decisions_binaires[dossier.identifiant_salarie] = statut

        self._journal_audit.enregistrer(
            porte="Porte 1 - Validation médicale",
            role_acteur="Référent santé au travail",
            identifiant_salarie=dossier.identifiant_salarie,
            action="DECISION_BINAIRE_EMISE",
            details={"decision": statut.value},
        )
        return statut

    def obtenir_statut_binaire(self, identifiant_salarie: str) -> Optional[StatutAdmissibiliteMedicale]:
        """Transmet UNIQUEMENT la décision binaire à l'administration RH."""
        return self._decisions_binaires.get(identifiant_salarie)


@dataclass
class ProfilAmenagement:
    identifiant_salarie: str
    statut: StatutAmenagement
    heure_debut_approuvee: str
    heure_fin_approuvee: str
    jours_ouvres_approuves: List[str]
    fuseau_horaire: str
    intervalle_evaluation_jours: int
    date_effet: str
    date_reexamen: str
    dispense_taches_production: bool = True


class PorteAutorisationAmenagement:
    """
    Porte 2 : Environnement d'autorisation de conformité RH.
    Hermétique aux diagnostics cliniques ; consomme uniquement la sortie binaire de la Porte 1.
    """

    def __init__(self, porte_medicale: PorteValidationMedicale, journal_audit: JournalAuditImmuable):
        self._porte_medicale = porte_medicale
        self._profils: Dict[str, ProfilAmenagement] = {}
        self._journal_audit = journal_audit

    def autoriser_amenagement(
        self,
        identifiant_salarie: str,
        heure_debut_approuvee: str,
        heure_fin_approuvee: str,
        jours_ouvres_approuves: List[str],
        fuseau_horaire: str,
        intervalle_evaluation_jours: int,
        date_effet: str,
        date_reexamen: str,
    ) -> ProfilAmenagement:
        if intervalle_evaluation_jours not in (30, 60, 90):
            raise ValueError("L'intervalle d'évaluation doit être un cycle fixe de 30, 60 ou 90 jours.")

        statut_med = self._porte_medicale.obtenir_statut_binaire(identifiant_salarie)
        if statut_med != StatutAdmissibiliteMedicale.ADMISSIBLE:
            raise PermissionError(
                f"Autorisation refusée : le statut Porte 1 est « {statut_med.value if statut_med else 'Manquant'} »."
            )

        profil = ProfilAmenagement(
            identifiant_salarie=identifiant_salarie,
            statut=StatutAmenagement.AUTORISE,
            heure_debut_approuvee=heure_debut_approuvee,
            heure_fin_approuvee=heure_fin_approuvee,
            jours_ouvres_approuves=jours_ouvres_approuves,
            fuseau_horaire=fuseau_horaire,
            intervalle_evaluation_jours=intervalle_evaluation_jours,
            date_effet=date_effet,
            date_reexamen=date_reexamen,
        )
        self._profils[identifiant_salarie] = profil

        self._journal_audit.enregistrer(
            porte="Porte 2 - Autorisation de l'aménagement",
            role_acteur="Directeur de la conformité RH",
            identifiant_salarie=identifiant_salarie,
            action="ACTIVATION_PERIODE_AMENAGEMENT",
            details={
                "statut": profil.statut.value,
                "intervalle_jours": str(intervalle_evaluation_jours),
                "horaire": f"{heure_debut_approuvee}-{heure_fin_approuvee} ({fuseau_horaire})",
            },
        )
        return profil

    def declencher_controle_etape(self, identifiant_salarie: str, jour_controle: int) -> StatutAmenagement:
        """
        Applique les points de contrôle à 30/60/90 jours.
        L'expiration n'entraîne jamais un licenciement automatique.
        """
        profil = self._profils.get(identifiant_salarie)
        if not profil:
            raise KeyError(f"Aucun profil d'aménagement trouvé pour {identifiant_salarie}")

        if jour_controle >= profil.intervalle_evaluation_jours:
            profil.statut = StatutAmenagement.EXPIRE_EXAMEN
            self._journal_audit.enregistrer(
                porte="Porte 2 - Évaluation et sortie",
                role_acteur="Directeur de la conformité RH",
                identifiant_salarie=identifiant_salarie,
                action="PERIODE_EXPIREE_EXAMEN_INTERACTIF_REQUIS",
                details={
                    "jour_controle": str(jour_controle),
