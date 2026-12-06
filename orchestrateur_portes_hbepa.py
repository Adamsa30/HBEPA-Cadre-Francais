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

                    "garde_fou": "L'expiration n'entraîne pas la rupture du contrat ; examen interactif engagé.",
                },
            )
        else:
            self._journal_audit.enregistrer(
                porte="Porte 2 - Évaluation et sortie",
                role_acteur="Directeur de la conformité RH",
                identifiant_salarie=identifiant_salarie,
                action="CONTROLE_ETAPE_VALIDE",
                details={"jour_controle": str(jour_controle), "statut": profil.statut.value},
            )
        return profil.statut

    def obtenir_profil(self, identifiant_salarie: str) -> Optional[ProfilAmenagement]:
        return self._profils.get(identifiant_salarie)


@dataclass
class RelevePointage:
    id_releve: str
    identifiant_salarie: str
    date: str
    pointage_arrivee_utc: str
    pointage_depart_utc: Optional[str]
    id_session_vpn: str
    mfa_verifie: bool
    classification: CodeClassificationTemps
    heures_enregistrees: float = 0.0
    signale_pour_examen: bool = False
    historique_corrections: List[Dict[str, str]] = field(default_factory=list)


class PorteSecuriteReseauEtPointage:
    """
    Porte 3 : Sécurité réseau (IdP/VPN/MFA) et suivi d'intégrité des présences.
    Vérifie la présence authentifiée à distance sans surveillance intrusive
    et interdit toute fausse certification de travail productif.
    """

    def __init__(self, porte_autorisation: PorteAutorisationAmenagement, journal_audit: JournalAuditImmuable):
        self._porte_autorisation = porte_autorisation
        self._sessions_vpn_actives: Dict[str, str] = {}
        self._releves: Dict[str, RelevePointage] = {}
        self._journal_audit = journal_audit

    def authentifier_session_vpn(self, identifiant_salarie: str, mfa_verifie: bool) -> str:
        if not mfa_verifie:
            self._journal_audit.enregistrer(
                porte="Porte 3 - Sécurité réseau",
                role_acteur="Administrateur sécurité réseau",
                identifiant_salarie=identifiant_salarie,
                action="ECHEC_AUTHENTIFICATION_MFA",
                details={"motif": "Vérification MFA requise"},
            )
            raise PermissionError("L'authentification multifacteurs (MFA) est requise avant la connexion VPN.")

        id_session = f"VPN-{uuid.uuid4().hex[:12].upper()}"
        self._sessions_vpn_actives[identifiant_salarie] = id_session

        self._journal_audit.enregistrer(
            porte="Porte 3 - Sécurité réseau",
            role_acteur="Administrateur sécurité réseau",
            identifiant_salarie=identifiant_salarie,
            action="SESSION_VPN_ETABLIE",
            details={"id_session_vpn": id_session, "mfa_verifie": "True"},
        )
        return id_session

    def pointer_arrivee(self, identifiant_salarie: str, date_str: str) -> RelevePointage:
        profil = self._porte_autorisation.obtenir_profil(identifiant_salarie)
        if not profil or profil.statut != StatutAmenagement.AUTORISE:
            raise PermissionError("Le salarié ne dispose pas d'un profil HBEPA actif et autorisé.")

        id_session_vpn = self._sessions_vpn_actives.get(identifiant_salarie)
        signale = id_session_vpn is None

        releve = RelevePointage(
            id_releve=str(uuid.uuid4()),
            identifiant_salarie=identifiant_salarie,
            date=date_str,
            pointage_arrivee_utc=datetime.now(timezone.utc).isoformat(),
            pointage_depart_utc=None,
            id_session_vpn=id_session_vpn or "SESSION_VPN_MANQUANTE",
            mfa_verifie=not signale,
            classification=CodeClassificationTemps.TEMPS_HBEPA_APPROUVE,
            signale_pour_examen=signale,
        )
        self._releves[releve.id_releve] = releve

        if signale:
            profil.statut = StatutAmenagement.EN_PAUSE_ANOMALIE
            self._journal_audit.enregistrer(
                porte="Porte 3 - Intégrité du pointage",
                role_acteur="Administrateur sécurité réseau",
                identifiant_salarie=identifiant_salarie,
                action="ANOMALIE_SIGNALEE_SANS_VPN",
                details={
                    "id_releve": releve.id_releve,
                    "note": "Signalé pour examen humain ; ne constitue pas automatiquement une fraude.",
                },
            )
        else:
            self._journal_audit.enregistrer(
                porte="Porte 3 - Intégrité du pointage",
                role_acteur="Participant",
                identifiant_salarie=identifiant_salarie,
                action="POINTAGE_ARRIVEE_ENREGISTRE",
                details={
                    "id_releve": releve.id_releve,
                    "classification": releve.classification.value,
                    "id_session_vpn": id_session_vpn,
                },
            )
        return releve

    def pointer_depart(self, id_releve: str, heures_calculees: float) -> RelevePointage:
        releve = self._releves.get(id_releve)
        if not releve:
            raise KeyError(f"Relevé de pointage {id_releve} introuvable.")
        if releve.pointage_depart_utc is not None:
            raise ValueError("Le départ a déjà été enregistré pour ce relevé.")

        releve.pointage_depart_utc = datetime.now(timezone.utc).isoformat()
        releve.heures_enregistrees = round(heures_calculees, 2)

        self._journal_audit.enregistrer(
            porte="Porte 3 - Intégrité du pointage",
            role_acteur="Participant",
            identifiant_salarie=releve.identifiant_salarie,
            action="POINTAGE_DEPART_ENREGISTRE",
            details={
                "id_releve": releve.id_releve,
                "heures_enregistrees": str(releve.heures_enregistrees),
                "classification": releve.classification.value,
            },
        )
        return releve

    def soumettre_correction_temps(self, id_releve: str, heures_corrigees: float, motif: str) -> RelevePointage:
        """Journalise les corrections en toute transparence sans écraser l'historique."""
        releve = self._releves.get(id_releve)
        if not releve:
            raise KeyError(f"Relevé de pointage {id_releve} introuvable.")

        heures_precedentes = releve.heures_enregistrees
        releve.heures_enregistrees = round(heures_corrigees, 2)
        releve.signale_pour_examen = False
        enregistrement_correction = {
            "horodatage_utc": datetime.now(timezone.utc).isoformat(),
            "heures_precedentes": str(heures_precedentes),
            "heures_corrigees": str(releve.heures_enregistrees),
            "motif": motif,
        }
        releve.historique_corrections.append(enregistrement_correction)

        self._journal_audit.enregistrer(
            porte="Porte 3 - Intégrité du pointage",
            role_acteur="Directeur de la conformité RH",
            identifiant_salarie=releve.identifiant_salarie,
            action="CORRECTION_POINTAGE_JOURNALISEE",
            details=enregistrement_correction,
        )
        return releve

    def obtenir_releves_salarie(self, identifiant_salarie: str) -> List[RelevePointage]:
        return [r for r in self._releves.values() if r.identifiant_salarie == identifiant_salarie]


class PortePaieEtTempsDeTravail:
    """
    Porte 4 : Intégration de la paie et conformité de la durée du travail.
    Traite UNIQUEMENT l'identifiant salarié, la période de paie, les heures approuvées
    et le code d'aménagement. Strictement hermétique aux dossiers médicaux.
    """

    def __init__(self, porte_pointage: PorteSecuriteReseauEtPointage, journal_audit: JournalAuditImmuable):
        self._porte_pointage = porte_pointage
        self._journal_audit = journal_audit

    def generer_lot_paie(self, identifiant_salarie: str, periode_paie: str) -> Dict[str, object]:
        releves = self._porte_pointage.obtenir_releves_salarie(identifiant_salarie)
        releves_verifies = [
            r for r in releves
            if r.pointage_depart_utc is not None and not r.signale_pour_examen
        ]

        total_heures_approuvees = round(sum(r.heures_enregistrees for r in releves_verifies), 2)
        alerte_heures_sup = total_heures_approuvees > 40.0

        lot_paie = {
            "identifiant_salarie": identifiant_salarie,
            "periode_paie": periode_paie,
            "heures_approuvees": total_heures_approuvees,
            "code_amenagement": CodeClassificationTemps.TEMPS_HBEPA_APPROUVE.value,
            "examen_heures_supplementaires_signale": alerte_heures_sup,
            "travail_productif_certifie": False,
        }

        self._journal_audit.enregistrer(
            porte="Porte 4 - Paie et durée du travail",
            role_acteur="Service de la paie",
            identifiant_salarie=identifiant_salarie,
            action="LOT_PAIE_GENERE",
            details={
                "periode_paie": periode_paie,
                "heures_approuvees": str(total_heures_approuvees),
                "alerte_heures_sup": str(alerte_heures_sup),
            },
        )
        return lot_paie


class OrchestrateurPortesHBEPA:
    """Coordinateur principal reliant les portes isolées de gouvernance HBEPA."""

    def __init__(self):
        self.journal_audit = JournalAuditImmuable()
        self.porte_medicale = PorteValidationMedicale(self.journal_audit)
        self.porte_autorisation = PorteAutorisationAmenagement(self.porte_medicale, self.journal_audit)
        self.porte_securite_pointage = PorteSecuriteReseauEtPointage(self.porte_autorisation, self.journal_audit)
        self.porte_paie = PortePaieEtTempsDeTravail(self.porte_securite_pointage, self.journal_audit)


if __name__ == "__main__":
    orchestrateur = OrchestrateurPortesHBEPA()
    emp_id = "EMP-2026-0042"

    # Porte 1 : Validation médicale et d'éducation à la conduite
    dossier = DossierClinique(
        identifiant_salarie=emp_id,
        affection_admissible=True,

        resume_limitations_fonctionnelles="Limitations sévères liées aux tâches et déficit systémique de transport.",
        duree_prevue_jours=90,
        certification_professionnelle_verifiee=True,
        education_conduite_suivie=False,
    )
    resultat_med = orchestrateur.porte_medicale.evaluer_dossier(dossier)
    print(f"[Porte 1] Décision binaire : {resultat_med.value}")

    # Porte 2 : Autorisation de conformité RH (période de 30/60/90 jours)
    profil = orchestrateur.porte_autorisation.autoriser_amenagement(
        identifiant_salarie=emp_id,
        heure_debut_approuvee="09:00",
        heure_fin_approuvee="17:00",
        jours_ouvres_approuves=["Lun", "Mar", "Mer", "Jeu", "Ven"],
        fuseau_horaire="America/Indiana/Indianapolis",
        intervalle_evaluation_jours=90,
        date_effet="2026-12-07",
        date_reexamen="2027-03-07",
    )
    print(f"[Porte 2] Statut du profil : {profil.statut.value}")

    # Porte 3 : Authentification VPN + MFA et pointage électronique
    id_vpn = orchestrateur.porte_securite_pointage.authentifier_session_vpn(emp_id, mfa_verifie=True)
    releve = orchestrateur.porte_securite_pointage.pointer_arrivee(emp_id, "2026-12-07")
    orchestrateur.porte_securite_pointage.pointer_depart(releve.id_releve, heures_calculees=8.0)
    print(f"[Porte 3] Relevé {releve.id_releve} enregistré sous VPN {id_vpn} ({releve.classification.value})")

    # Porte 4 : Génération du lot isolé de paie
    lot_paie = orchestrateur.porte_paie.generer_lot_paie(emp_id, periode_paie="2026-12-01_au_2026-12-15")
    print(f"[Porte 4] Lot de paie : {json.dumps(lot_paie, indent=2, ensure_ascii=False)}")

    # Vérification de l'intégrité du journal d'audit inviolable
    print(
        f"[Audit] Intégrité de la chaîne vérifiée : {orchestrateur.journal_audit.verifier_integrite()} "
        f"({len(orchestrateur.journal_audit.evenements)} événements)"
    )
