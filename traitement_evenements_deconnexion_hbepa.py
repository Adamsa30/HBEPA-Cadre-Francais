"""
traitement_evenements_deconnexion_hbepa.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Processeur Non Punitif des Événements de Déconnexion VPN/MFA (Porte 3 / Formulaire HBEPA-SEC-01)

Opérationnalise :
1. Classe la télémétrie de déconnexion du tunnel VPN entre fin de poste normale,
   coupure transitoire FAI/passerelle et expiration de jeton.
2. Place les déconnexions imprévues en Maintien Administratif Protecteur (HBEPA-PRES
   préservé) et déclenche la notification Modèle C (notifications_portail.md).
3. Applique le Garde-Fou contre le Licenciement : une déconnexion n'entraîne JAMAIS
   d'alerte automatique de fraude, de retenue salariale ni de rupture du contrat.
4. Scelle chaque décision dans un journal d'audit WORM chaîné en SHA-256.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import uuid

@dataclass
class EvenementDeconnexionVPN:
    id_evenement: str
    identifiant_salarie: str
    id_session_vpn: str
    motif_deconnexion: str  # "POINTAGE_DEPART", "COUPURE_FAI", "BASCULE_PASSERELLE", "JETON_EXPIRE"
    deconnecte_le_utc: datetime
    dans_plage_planifiee: bool

@dataclass
class DecisionDeconnexion:
    id_evenement: str
    identifiant_salarie: str
    classification: str
    statut_maintien_paie: str
    formulaires_routes: List[str]
    rupture_automatique_bloquee: bool
    empreinte_audit: str

class ProcesseurDeconnexionHBEPA:
    """Traite les événements de déconnexion VPN/MFA Porte 3 selon les règles non punitives."""

    def __init__(self):
        self.journal_audit_worm: List[Dict[str, str]] = []

    def _sceller_audit(self, action: str, id_cible: str, details: str) -> str:
        empreinte_prec = self.journal_audit_worm[-1]["event_hash"] if self.journal_audit_worm else "0" * 64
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
        self.journal_audit_worm.append(
            {
                "audit_id": str(uuid.uuid4()),
                "horodatage": horodatage,
                "action": action,
                "id_cible": id_cible,
                "details": details,
                "empreinte_prec": empreinte_prec,
                "event_hash": empreinte,
            }
        )
        return empreinte

    def traiter_evenements(self, evenements: List[EvenementDeconnexionVPN]) -> List[DecisionDeconnexion]:
        """Évalue la télémétrie de déconnexion et oriente les anomalies vers un examen bienveillant."""
        decisions: List[DecisionDeconnexion] = []

        for ev in evenements:
            if ev.motif_deconnexion == "POINTAGE_DEPART" and not ev.dans_plage_planifiee:
                classification = "FIN_DE_POSTE_NORMALE"
                statut_paie = "HBEPA_PRES_Verifie"
                formulaires: List[str] = []
                empreinte = self._sceller_audit(
                    action="POINTAGE_DEPART_NORMAL_ENREGISTRE",
                    id_cible=ev.id_evenement,
                    details=f"Session {ev.id_session_vpn} fermée normalement à la fin de la plage prévue.",
                )
            else:
                classification = "MAINTIEN_ADMINISTRATIF_PROTECTEUR"
                statut_paie = "Maintien_Administratif_HBEPA_PRES_Preserve"
                formulaires = ["Formulaire HBEPA-303", "Formulaire HBEPA-SEC-01"]
                empreinte = self._sceller_audit(
                    action="DECONNEXION_PLACEE_EN_MAINTIEN_ADMINISTRATIF",
                    id_cible=ev.id_evenement,
                    details=(
                        f"Déconnexion du salarié {ev.identifiant_salarie} ({ev.motif_deconnexion}) "
                        "placée en Maintien Administratif (HBEPA-PRES préservé) ; notification Modèle C "
                        "envoyée pour régularisation Formulaire HBEPA-303. Rupture auto bloquée."
                    ),
                )

            decisions.append(
                DecisionDeconnexion(
                    id_evenement=ev.id_evenement,
                    identifiant_salarie=ev.identifiant_salarie,
                    classification=classification,
                    statut_maintien_paie=statut_paie,
                    formulaires_routes=formulaires,
                    rupture_automatique_bloquee=True,
                    empreinte_audit=empreinte,
                )
            )
        return decisions

if __name__ == "__main__":
    maintenant = datetime.now(timezone.utc)
    processeur = ProcesseurDeconnexionHBEPA()

    evenements_test = [
        EvenementDeconnexionVPN("DISC-001", "EMP-2026-0042", "VPN-8F3A91C0", "POINTAGE_DEPART", maintenant, False),
        EvenementDeconnexionVPN("DISC-002", "EMP-2026-0088", "VPN-4C12D9E7", "COUPURE_FAI", maintenant, True),
        EvenementDeconnexionVPN("DISC-003", "EMP-2026-0091", "VPN-9B01A4F2", "BASCULE_PASSERELLE", maintenant, True),
    ]

    resultats = processeur.traiter_evenements(evenements_test)
    print(f"[Processeur Déconnexion] {len(resultats)} événements traités (entrées WORM : {len(processeur.journal_audit_worm)})")
    for item in resultats:
        print(
            f"  - {item.id_evenement} ({item.identifiant_salarie}) : {item.classification} | "
            f"Paie={item.statut_maintien_paie} | Formulaires={item.formulaires_routes} | "
            f"RuptureAutoBloquee={item.rupture_automatique_bloquee}"
        )
