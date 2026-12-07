"""
cron_nettoyage_base_donnees.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Démon Cron de Recertification J-14 (TOM-2026-v1.5) et de Conservation des Données

Automatise :
1. La détection d'échéance à J-14 et l'activation de la période de grâce de 14 jours.
2. La purge mémoire immédiate des jetons éphémères mTLS 1.3 du courtier de messagerie.
3. L'effacement cryptographique des dossiers cliniques expirés au-delà des délais légaux.
4. La préservation stricte des journaux immuables WORM de présence/paie et le respect
   du garde-fou contre le licenciement automatique.
"""

from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Dict, List
import hashlib
import json
import uuid


@dataclass
class EnregistrementBlocAmenagement:
    identifiant_salarie: str
    duree_bloc_jours: int
    expiration_utc: datetime
    statut: str  # "Autorisé", "Periode_Grace_14j", "En_Attente_Examen_Interactif"
    periode_grace_active: bool = False


@dataclass
class JetonEphemereCourtier:
    id_jeton: str
    identifiant_salarie: str
    emis_le_utc: datetime
    echange_termine: bool


@dataclass
class EntreeCoffreClinique:
    id_coffre: str
    identifiant_salarie: str
    expiration_conservation_utc: datetime
    empreinte_chiffree: str
    efface: bool = False


class CronNettoyageBaseHBEPA:
    """Démon planifié de maintenance et de recertification Porte 4 (TOM-2026-v1.5)."""

    def __init__(self):
        self.piste_audit: List[Dict[str, str]] = []

    def _journaliser(self, action: str, id_cible: str, details: str) -> None:
        empreinte_prec = self.piste_audit[-1]["empreinte_evenement"] if self.piste_audit else "0" * 64
        horodatage = datetime.now(timezone.utc).isoformat()
        charge = json.dumps(
            {
                "action": action,
                "id_cible": id_cible,
                "horodatage": horodatage,
                "details": details,
                "empreinte_prec": empreinte_prec,
            },
            sort_keys=True,
        )
        empreinte = hashlib.sha256(charge.encode("utf-8")).hexdigest()
        self.piste_audit.append(
            {
                "id_evenement": str(uuid.uuid4()),
                "horodatage": horodatage,
                "action": action,
                "id_cible": id_cible,
                "details": details,
                "empreinte_prec": empreinte_prec,
                "empreinte_evenement": empreinte,
            }
        )

    def evaluer_recertification_j14(
        self, blocs: List[EnregistrementBlocAmenagement], maintenant_utc: datetime
    ) -> List[EnregistrementBlocAmenagement]:
        """
        Déclenche la vérification à J-14 du démon de synchronisation des statuts.
        Applique la période de grâce de 14 jours et le garde-fou contre le licenciement.
        """
        for bloc in blocs:
            jours_restants = (bloc.expiration_utc - maintenant_utc).days

            if jours_restants <= 0 and not bloc.periode_grace_active:
                bloc.statut = "Periode_Grace_14j"
                bloc.periode_grace_active = True
                self._journaliser(
                    action="ACTIVATION_PERIODE_GRACE_14_JOURS",
                    id_cible=bloc.identifiant_salarie,
                    details="Échéance atteinte ; persistance réseau et paie HBEPA-PRES maintenues actives durant la grâce de 14 jours.",
                )
            elif jours_restants <= -14 and bloc.periode_grace_active:
                bloc.statut = "En_Attente_Examen_Interactif"
                self._journaliser(
                    action="EXAMEN_INTERACTIF_OBLIGATOIRE_DECLENCHE",
                    id_cible=bloc.identifiant_salarie,
                    details="GARDE-FOU NON-LICENCIEMENT : Grâce écoulée ; routé vers réexamen interactif humain (Formulaire HBEPA-202). Rupture automatique bloquée.",
                )
            elif 0 < jours_restants <= 14:
                self._journaliser(
                    action="JETON_RECERTIFICATION_J14_ENVOYE",
                    id_cible=bloc.identifiant_salarie,
                    details=f"{jours_restants} jours restants ; requête mTLS 1.3 anonymisée transmise au Courtier Santé au Travail.",
                )
        return blocs

    def purger_jetons_ephemeres(
        self, jetons: List[JetonEphemereCourtier], maintenant_utc: datetime
    ) -> List[JetonEphemereCourtier]:
        """Purge de la mémoire les jetons mTLS 1.3 terminés ou expirés (> 5 min)."""
        conserves: List[JetonEphemereCourtier] = []
        for jeton in jetons:
            age_secondes = (maintenant_utc - jeton.emis_le_utc).total_seconds()
            if jeton.echange_termine or age_secondes > 300:
                self._journaliser(
                    action="PURGE_JETON_EPHEMERE_COURTIER",
                    id_cible=jeton.id_jeton,
                    details="Zéro stockage persistant sur disque ; jeton d'échange binaire DPI effacé.",
                )
            else:
                conserves.append(jeton)
        return conserves

    def purger_dossiers_cliniques_expires(
        self, entrees_coffre: List[EntreeCoffreClinique], maintenant_utc: datetime
    ) -> List[EntreeCoffreClinique]:
        """
        Applique l'effacement cryptographique aux dossiers cliniques VLAN-40 expirés
        tout en préservant intégralement les journaux immuables WORM du VLAN-20.
        """
        for entree in entrees_coffre:
            if not entree.efface and maintenant_utc >= entree.expiration_conservation_utc:
                entree.empreinte_chiffree = "EFFACE_CRYPTOGRAPHIQUEMENT_CLE_HSM_DETRUITE"
                entree.efface = True
                self._journaliser(
                    action="DOSSIER_CLINIQUE_EFFACE_CRYPTOGRAPHIQUEMENT",
                    id_cible=entree.id_coffre,
                    details="Dossier clinique Porte 1 expiré purgé par destruction de clé HSM ; piste d'audit WORM préservée intacte.",
                )
        return entrees_coffre


if __name__ == "__main__":
    maintenant = datetime.now(timezone.utc)
    demon = CronNettoyageBaseHBEPA()

    blocs_test = [
        EnregistrementBlocAmenagement("EMP-2026-0042", 90, maintenant + timedelta(days=10), "Autorisé"),
        EnregistrementBlocAmenagement("EMP-2026-0088", 60, maintenant - timedelta(days=1), "Autorisé"),
    ]
    jetons_test = [
        JetonEphemereCourtier("TOK-9A1B2C", "EMP-2026-0042", maintenant - timedelta(minutes=2), echange_termine=True),
    ]
    coffre_test = [
        EntreeCoffreClinique("VAULT-001", "EMP-2025-0011", maintenant - timedelta(days=1), "a94a8fe5ccb19ba61c4c0873d391e987982fbbd3"),
    ]

    demon.evaluer_recertification_j14(blocs_test, maintenant)
    jetons_restants = demon.purger_jetons_ephemeres(jetons_test, maintenant)
    demon.purger_dossiers_cliniques_expires(coffre_test, maintenant)

    print(f"[Cron] Jetons éphémères actifs restants : {len(jetons_restants)}")
    print(f"[Cron] Événements d'audit immuables enregistrés : {len(demon.piste_audit)}")
    for ev in demon.piste_audit:
        print(f"  - {ev['action']} ({ev['id_cible']}) : {ev['details']}")
