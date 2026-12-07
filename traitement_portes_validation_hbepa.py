"""
traitement_portes_validation_hbepa.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Moteur de Validation Multi-Portes par Lots et Routage de Cohorte (Portes 1 à 4)

Opérationnalise :
1. Évalue séquentiellement des lots de dossiers à travers la Porte 1 (Pare-Feu Clinique
   Isolé), la Porte 2 (Autorisation et Dispense de Quotas), la Porte 3 (MFA/VPN AAL2)
   et la Porte 4 (Routage Paie HBEPA-PRES Hermétique au Médical).
2. Applique la ségrégation médicale stricte : aucune donnée clinique ne franchit la Porte 1.
3. Applique le Garde-Fou contre le Licenciement : les dossiers incomplets ou non vérifiés
   sont orientés vers un examen bienveillant — jamais vers une rupture automatique.
4. Scelle chaque décision dans un journal d'audit WORM chaîné en SHA-256.
"""

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Dict, List
import hashlib
import json
import uuid

@dataclass
class EntreeCandidatPortes:
    identifiant_salarie: str
    affection_admissible: bool
    education_conduite_suivie: bool
    formulaire_hbepa_101_signe: bool
    niveau_assurance_mfa: str  # "NIST-800-63-AAL2", "NIST-800-63-AAL3", ou "AUCUN"
    tunnel_vpn_actif: bool
    heures_planifiees: float

@dataclass
class ResultatValidationPortes:
    identifiant_salarie: str
    balise_binaire_porte1: str
    porte2_autorisee: bool
    porte3_presence_verifiee: bool
    code_paie_porte4: str
    heures_hbepa_pres_approuvees: float
    travail_productif_certifie: bool
    empreinte_audit: str

class ProcesseurLotPortesHBEPA:
    """Moteur séquentiel de validation en quatre portes pour les cohortes pilotes HBEPA."""

    NIVEAUX_MFA_VALIDES = {"NIST-800-63-AAL2", "NIST-800-63-AAL3"}

    def __init__(self):
        self.journal_audit_worm: List[Dict[str, str]] = []

    def _sceller_audit(self, action: str, identifiant_salarie: str, details: str) -> str:
        empreinte_prec = self.journal_audit_worm[-1]["event_hash"] if self.journal_audit_worm else "0" * 64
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
        self.journal_audit_worm.append(
            {
                "audit_id": str(uuid.uuid4()),
                "horodatage": horodatage,
                "action": action,
                "identifiant_salarie": identifiant_salarie,
                "details": details,
                "empreinte_prec": empreinte_prec,
                "event_hash": empreinte,
            }
        )
        return empreinte

    def traiter_lot(self, candidats: List[EntreeCandidatPortes]) -> List[ResultatValidationPortes]:
        """Évalue une cohorte sur les Portes 1 à 4 tout en maintenant l'isolation clinique."""
        resultats: List[ResultatValidationPortes] = []

        for c in candidats:
            # Porte 1 : Pare-Feu Clinique et Éducation à la Conduite (Sortie Binaire Seule)
            if c.affection_admissible and not c.education_conduite_suivie:
                balise_p1 = "Admissible"
            elif c.affection_admissible:
                balise_p1 = "Informations supplémentaires requises"
            else:
                balise_p1 = "Non admissible"

            # Porte 2 : Autorisation de l'Aménagement et Dispense des Quotas
            p2_ok = (balise_p1 == "Admissible") and c.formulaire_hbepa_101_signe

            # Porte 3 : Vérification Cryptographique VPN et MFA NIST AAL2/AAL3
            p3_ok = (
                p2_ok
                and c.tunnel_vpn_actif
                and (c.niveau_assurance_mfa in self.NIVEAUX_MFA_VALIDES)
            )

            # Porte 4 : Routage Paie HBEPA-PRES Hermétique aux Données Médicales
            heures_approuvees = round(c.heures_planifiees, 2) if p3_ok else 0.0
            code_paie = "HBEPA-PRES" if p3_ok else "EN_ATTENTE_EXAMEN_BIENVEILLANT"

            empreinte = self._sceller_audit(
                action="VALIDATION_MULTI_PORTES_LOT_EXECUTEE",
                identifiant_salarie=c.identifiant_salarie,
                details=(
                    f"Porte1={balise_p1} | Porte2={p2_ok} | Porte3={p3_ok} | "
                    f"CodePaie={code_paie} ({heures_approuvees}h). Rupture auto bloquée."
                ),
            )

            resultats.append(
                ResultatValidationPortes(
                    identifiant_salarie=c.identifiant_salarie,
                    balise_binaire_porte1=balise_p1,
                    porte2_autorisee=p2_ok,
                    porte3_presence_verifiee=p3_ok,
                    code_paie_porte4=code_paie,
                    heures_hbepa_pres_approuvees=heures_approuvees,
                    travail_productif_certifie=False,
                    empreinte_audit=empreinte,
                )
            )
        return resultats

if __name__ == "__main__":
    processeur = ProcesseurLotPortesHBEPA()
    cohorte = [
        EntreeCandidatPortes("EMP-2026-0042", True, False, True, "NIST-800-63-AAL2", True, 8.0),
        EntreeCandidatPortes("EMP-2026-0088", True, False, True, "AUCUN", False, 8.0),
        EntreeCandidatPortes("EMP-2026-0091", False, True, False, "NIST-800-63-AAL2", True, 8.0),
    ]

    resultats = processeur.traiter_lot(cohorte)
    print(f"[Processeur Lot Portes] {len(resultats)} dossiers évalués (entrées WORM : {len(processeur.journal_audit_worm)})")
    for res in resultats:
        print(
            f"  - {res.identifiant_salarie} : Porte1='{res.balise_binaire_porte1}' | Porte2={res.porte2_autorisee} | "
            f"Porte3={res.porte3_presence_verifiee} | {res.code_paie_porte4}={res.heures_hbepa_pres_approuvees}h"
        )
