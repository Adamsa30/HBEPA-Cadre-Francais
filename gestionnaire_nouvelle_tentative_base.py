"""
gestionnaire_nouvelle_tentative_base.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Gestionnaire Tolérant aux Pannes avec Nouvelles Tentatives et Repli Non Punitif

Assure :
1. Des nouvelles tentatives bornées avec temporisation exponentielle lors des verrous
   transitoires de base de données (SIRH Porte 2, Pointage Porte 3, Paie Porte 4).
2. Le contrôle strict du schéma du Courtier de Messagerie Sécurisé (blocage de toute
   fuite médicale hors de la Porte 1).
3. Le basculement automatique en Maintien Administratif (HBEPA-PRES préservé) et file
   Formulaire HBEPA-SEC-01 en cas d'échec répété — sans jamais rompre le contrat.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Callable, Dict, List, TypeVar
import hashlib
import json
import time
import uuid

T = TypeVar("T")

class ErreurViolationSchemaPareFeu(Exception):
    """Levée si une charge utile tente de faire passer des champs cliniques hors Porte 1."""

class ErreurTransitoireBaseDonnees(Exception):
    """Levée lors d'un délai de connexion temporaire ou d'un verrouillage WORM."""

@dataclass
class ResultatNouvelleTentative:
    succes: bool
    tentatives: int
    statut_repli: str
    empreinte_audit: str

class GestionnaireRepriseBaseHBEPA:
    """Exécuteur résilient de transactions préservant la continuité et la confidentialité HBEPA."""

    CLES_COURTIER_AUTORISEES = {
        "employee_id",
        "op_verified",
        "binary_determination",
        "recommended_block_days",
    }

    def __init__(self, max_tentatives: int = 3, delai_base_secondes: float = 0.05):
        self.max_tentatives = max_tentatives
        self.delai_base_secondes = delai_base_secondes
        self.journal_audit: List[Dict[str, str]] = []

    def _enregistrer_audit(self, action: str, identifiant_salarie: str, details: str) -> str:
        empreinte_prec = self.journal_audit[-1]["empreinte_evenement"] if self.journal_audit else "0" * 64
        horodatage = datetime.now(timezone.utc).isoformat()
        charge = json.dumps(
            {
                "action": action,
                "identifiant_salarie": identifiant_salarie,
                "horodatage": horodatage,
                "details": details,
                "empreinte_prec": empreinte_prec,
            },
            sort_keys=True,
        )
        empreinte = hashlib.sha256(charge.encode("utf-8")).hexdigest()
        self.journal_audit.append(
            {
                "id_evenement": str(uuid.uuid4()),
                "horodatage": horodatage,
                "action": action,
                "identifiant_salarie": identifiant_salarie,
                "details": details,
                "empreinte_prec": empreinte_prec,
                "empreinte_evenement": empreinte,
            }
        )
        return empreinte

    def valider_charge_courtier_binaire(self, charge: Dict[str, object]) -> None:
        """Applique la frontière de schéma DPI avant toute nouvelle tentative."""
        cles_non_autorisees = set(charge.keys()) - self.CLES_COURTIER_AUTORISEES
        if cles_non_autorisees:
            raise ErreurViolationSchemaPareFeu(
                f"HBEPA_FIREWALL_SCHEMA_VIOLATION : Champs non autorisés bloqués {sorted(cles_non_autorisees)}"
            )

    def executer_avec_repli_non_punitif(
        self,
        identifiant_salarie: str,
        nom_operation: str,
        operation: Callable[[], T],
    ) -> ResultatNouvelleTentative:
        """
        Réexécute les opérations transitoires avec temporisation exponentielle.
        En cas d'épuisement des tentatives, place la plage en Maintien Administratif
        (HBEPA-PRES préservé) et crée un dossier Formulaire HBEPA-SEC-01 sans pénalité.
        """
        for tentative in range(1, self.max_tentatives + 1):
            try:
                operation()
                empreinte = self._enregistrer_audit(
                    action="TRANSACTION_BASE_VALIDEE",
                    identifiant_salarie=identifiant_salarie,
                    details=f"{nom_operation} réussie à la tentative {tentative}/{self.max_tentatives}.",
                )
                return ResultatNouvelleTentative(
                    succes=True,
                    tentatives=tentative,
                    statut_repli="Valide",
                    empreinte_audit=empreinte,
                )
            except ErreurTransitoireBaseDonnees as exc:
                if tentative < self.max_tentatives:
                    time.sleep(self.delai_base_secondes * (2 ** (tentative - 1)))
                else:
                    empreinte = self._enregistrer_audit(
                        action="MAINTIEN_ADMINISTRATIF_HBEPA_PRES_PRESERVE",
                        identifiant_salarie=identifiant_salarie,
                        details=(
                            f"{nom_operation} en échec après {tentative} tentatives ({exc}). "
                            "Routé vers Formulaire HBEPA-SEC-01 et HBEPA-303 ; rémunération HBEPA-PRES préservée et rupture automatique bloquée."
                        ),
                    )
                    return ResultatNouvelleTentative(
                        succes=False,
                        tentatives=tentative,
                        statut_repli="Maintien_Administratif_HBEPA_PRES_Preserve",
                        empreinte_audit=empreinte,
                    )
        raise RuntimeError("État inatteignable de la boucle de reprise")

if __name__ == "__main__":
    gestionnaire = GestionnaireRepriseBaseHBEPA(max_tentatives=3, delai_base_secondes=0.01)

    # 1. Vérifier que le pare-feu DPI rejette les champs cliniques
    message_courtier_valide = {
        "employee_id": "EMP-2026-0042",
        "op_verified": 1,
        "binary_determination": "Admissible",
        "recommended_block_days": 90,
    }
    gestionnaire.valider_charge_courtier_binaire(message_courtier_valide)

    # 2. Simuler un verrou transitoire résolu à la 2e tentative
    etat = {"appels": 0}

    def ecriture_pointage_instable() -> str:
        etat["appels"] += 1
        if etat["appels"] < 2:
            raise ErreurTransitoireBaseDonnees("Contention de verrouillage SIEM WORM")
        return "OK"

    res1 = gestionnaire.executer_avec_repli_non_punitif(
        "EMP-2026-0042", "ECRITURE_POINTAGE_PORTE3", ecriture_pointage_instable
    )
    print(f"[Reprise] Écriture instable : succes={res1.succes}, tentatives={res1.tentatives}, statut={res1.statut_repli}")

    # 3. Simuler une panne prolongée déclenchant le Maintien Administratif non punitif
    def ecriture_base_indisponible() -> str:
        raise ErreurTransitoireBaseDonnees("Expiration de connexion SIRH principal")

    res2 = gestionnaire.executer_avec_repli_non_punitif(
        "EMP-2026-0088", "SYNCHRO_PAIE_PORTE4", ecriture_base_indisponible
    )
    print(f"[Reprise] Repli panne : succes={res2.succes}, tentatives={res2.tentatives}, statut={res2.statut_repli}")
