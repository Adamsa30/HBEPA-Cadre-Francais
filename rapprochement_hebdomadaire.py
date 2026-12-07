"""
rapprochement_hebdomadaire.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Moteur Hebdomadaire de Rapprochement de la Paie (FLSA) avec Reprises Tolérantes aux Pannes

Opérationnalise le rapprochement hebdomadaire Porte 3 / Porte 4 :
1. Agrège par participant les heures hebdomadaires vérifiées HBEPA-PRES.
2. Applique le contrôle des heures supplémentaires (> 40,0 h/semaine) et zéro fausse certification.
3. Dirige les pointages incomplets ou sans session VPN/MFA vers le Formulaire HBEPA-303 / SEC-01
   sans bloquer les heures validées ni déclencher de rupture du contrat.
4. Transmet le lot de paie avec nouvelles tentatives bornées et temporisation exponentielle.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import time
import uuid


class ErreurTransitoireSynchroPaie(Exception):
    """Levée lorsque le service externe de paie expire temporairement."""


@dataclass
class EnregistrementPosteHebdo:
    id_entree: str
    identifiant_salarie: str
    date_str: str
    heures_enregistrees: float
    vpn_verifie: bool
    mfa_verifie: bool
    depart_enregistre: bool


@dataclass
class ElementLotPaieHebdo:
    identifiant_salarie: str
    fin_semaine: str
    heures_hbepa_pres_verifiees: float
    alerte_heures_supplementaires: bool
    entrees_en_attente_examen: List[str]
    travail_productif_certifie: bool
    empreinte_lot: str


class MoteurRapprochementHebdoFLSA:
    """Rapprochement hebdomadaire de paie conforme FLSA avec logique de reprise non punitive."""

    def __init__(self, max_tentatives: int = 3, delai_base_secondes: float = 0.02):
        self.max_tentatives = max_tentatives
        self.delai_base_secondes = delai_base_secondes
        self.journal_audit: List[Dict[str, str]] = []

    def _ajouter_audit(self, action: str, id_cible: str, details: str) -> str:
        empreinte_prec = self.journal_audit[-1]["empreinte_evenement"] if self.journal_audit else "0" * 64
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
        self.journal_audit.append(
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
        return empreinte

    def rapprocher_semaine(
        self, fin_semaine: str, postes: List[EnregistrementPosteHebdo]
    ) -> List[ElementLotPaieHebdo]:
        """Regroupe les postes par salarié et sépare les heures vérifiées des alertes d'examen."""
        groupes: Dict[str, List[EnregistrementPosteHebdo]] = {}
        for poste in postes:
            groupes.setdefault(poste.identifiant_salarie, []).append(poste)

        elements_lot: List[ElementLotPaieHebdo] = []
        for identifiant_salarie, postes_salarie in sorted(groupes.items()):
            heures_verifiees = 0.0
            entrees_retenues: List[str] = []

            for p in postes_salarie:
                if p.depart_enregistre and p.vpn_verifie and p.mfa_verifie:
                    heures_verifiees += p.heures_enregistrees
                else:
                    entrees_retenues.append(p.id_entree)
                    self._ajouter_audit(
                        action="POSTE_ROUTE_VERS_EXAMEN_HBEPA_303",
                        id_cible=p.id_entree,
                        details=(
                            f"Poste du salarié {identifiant_salarie} le {p.date_str} placé en "
                            "examen bienveillant Formulaire HBEPA-303 / SEC-01 ; rupture auto bloquée."
                        ),
                    )

            heures_verifiees = round(heures_verifiees, 2)
            alerte_heures_sup = heures_verifiees > 40.0
            charge_empreinte = json.dumps(
                {
                    "identifiant_salarie": identifiant_salarie,
                    "fin_semaine": fin_semaine,
                    "heures_hbepa_pres_verifiees": heures_verifiees,
                    "alerte_heures_supplementaires": alerte_heures_sup,
                    "travail_productif_certifie": False,
                },
                sort_keys=True,
            )
            empreinte_lot = hashlib.sha256(charge_empreinte.encode("utf-8")).hexdigest()

            elements_lot.append(
                ElementLotPaieHebdo(
                    identifiant_salarie=identifiant_salarie,
                    fin_semaine=fin_semaine,
                    heures_hbepa_pres_verifiees=heures_verifiees,
                    alerte_heures_supplementaires=alerte_heures_sup,
                    entrees_en_attente_examen=entrees_retenues,
                    travail_productif_certifie=False,
                    empreinte_lot=empreinte_lot,
                )
            )
        return elements_lot

    def transmettre_lot_avec_reprise(
        self, fin_semaine: str, lot: List[ElementLotPaieHebdo], simuler_instabilite: bool = False
    ) -> bool:
        """Transmet le lot hebdomadaire HBEPA-PRES avec nouvelles tentatives exponentielles."""
        for tentative in range(1, self.max_tentatives + 1):
            try:
                if simuler_instabilite and tentative == 1:
                    raise ErreurTransitoireSynchroPaie("Délai d'attente de la passerelle de paie")
                self._ajouter_audit(
                    action="LOT_PAIE_HEBDOMADAIRE_TRANSMIS",
                    id_cible=fin_semaine,
                    details=(
                        f"{len(lot)} relevés HBEPA-PRES hermétiques au médical transmis à la "
                        f"tentative {tentative}/{self.max_tentatives}."
                    ),
                )
                return True
            except ErreurTransitoireSynchroPaie as exc:
                if tentative < self.max_tentatives:
                    time.sleep(self.delai_base_secondes * (2 ** (tentative - 1)))
                else:
                    self._ajouter_audit(
                        action="LOT_HEBDO_EN_MAINTIEN_ADMINISTRATIF",
                        id_cible=fin_semaine,
                        details=(
                            f"Synchronisation différée après {tentative} tentatives ({exc}) ; "
                            "soldes HBEPA-PRES préservés pour le cycle suivant."
                        ),
                    )
                    return False
        return False


if __name__ == "__main__":
    moteur = MoteurRapprochementHebdoFLSA(max_tentatives=3, delai_base_secondes=0.01)
    postes_test = [
        EnregistrementPosteHebdo("SHF-001", "EMP-2026-0042", "2026-12-07", 8.0, True, True, True),
        EnregistrementPosteHebdo("SHF-002", "EMP-2026-0042", "2026-12-08", 8.0, True, True, True),
        EnregistrementPosteHebdo("SHF-003", "EMP-2026-0042", "2026-12-09", 8.0, True, True, True),
        EnregistrementPosteHebdo("SHF-004", "EMP-2026-0042", "2026-12-10", 8.0, True, True, True),
        EnregistrementPosteHebdo("SHF-005", "EMP-2026-0042", "2026-12-11", 8.0, True, True, True),
        EnregistrementPosteHebdo("SHF-006", "EMP-2026-0088", "2026-12-07", 8.0, False, True, True),
    ]

    rapproche = moteur.rapprocher_semaine("2026-12-11", postes_test)
    transmis = moteur.transmettre_lot_avec_reprise("2026-12-11", rapproche, simuler_instabilite=True)

    print(f"[Rapprochement FLSA] Lot transmis : {transmis} ({len(rapproche)} salariés)")
    for el in rapproche:
        print(
            f"  - {el.identifiant_salarie} : {el.heures_hbepa_pres_verifiees}h HBEPA-PRES | "
            f"Alerte HS={el.alerte_heures_supplementaires} | En examen={el.entrees_en_attente_examen}"
        )
