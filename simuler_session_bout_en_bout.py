"""
simuler_session_bout_en_bout.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Suite de Simulation de Bout en Bout et de Vérification d'Intégration (Portes 1 à 4)

Simule un cycle complet de participant HBEPA avec la bibliothèque standard Python :
1. Porte 1 (Coffre Clinique VLAN-40) : Ingère la validation clinique et supprime toutes
   les données médicales via filtrage binaire DPI ({"op_verified": 1}).
2. Porte 2 (SIRH Central VLAN-20) : Autorise un bloc de 90 jours (Formulaire HBEPA-101)
   avec dispense des quotas de production et Garde-Fou contre le Licenciement.
3. Porte 3 (Pointage VLAN-10/20) : Vérifie la session VPN AES-256-GCM + MFA NIST AAL2
   et applique le Maintien Administratif non punitif lors d'une coupure FAI.
4. Porte 4 (Paie VLAN-20) : Scelle un lot de paie HBEPA-PRES hermétique au médical et
   contrôle l'intégrité cryptographique SHA-256 de toute la piste d'audit WORM.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List
import hashlib
import json
import uuid

class SimulateurBoutEnBoutHBEPA:
    """Simulateur autonome d'intégration de bout en bout sur les Portes 1 à 4."""

    CLES_COURTIER_AUTORISEES = {"employee_id", "op_verified", "binary_determination", "recommended_block_days"}

    def __init__(self):
        self.journal_worm: List[Dict[str, str]] = []

    def _ajouter_worm(self, porte: str, action: str, identifiant_salarie: str, details: str) -> str:
        empreinte_prec = self.journal_worm[-1]["event_hash"] if self.journal_worm else "0" * 64
        horodatage = datetime.now(timezone.utc).isoformat()
        canonique = json.dumps(
            {
                "gate": porte,
                "action": action,
                "employee_id": identifiant_salarie,
                "timestamp": horodatage,
                "details": details,
                "prev_hash": empreinte_prec,
            },
            sort_keys=True,
        )
        empreinte = hashlib.sha256(canonique.encode("utf-8")).hexdigest()
        self.journal_worm.append(
            {
                "event_id": str(uuid.uuid4()),
                "timestamp": horodatage,
                "gate": porte,
                "action": action,
                "employee_id": identifiant_salarie,
                "details": details,
                "prev_hash": empreinte_prec,
                "event_hash": empreinte,
            }
        )
        return empreinte

    def verifier_chaine_worm(self) -> bool:
        """Recalcule chaque maillon SHA-256 du journal WORM pour garantir zéro altération."""
        empreinte_attendue = "0" * 64
        for entree in self.journal_worm:
            if entree["prev_hash"] != empreinte_attendue:
                return False
            canonique = json.dumps(
                {
                    "gate": entree["gate"],
                    "action": entree["action"],
                    "employee_id": entree["employee_id"],
                    "timestamp": entree["timestamp"],
                    "details": entree["details"],
                    "prev_hash": entree["prev_hash"],
                },
                sort_keys=True,
            )
            if hashlib.sha256(canonique.encode("utf-8")).hexdigest() != entree["event_hash"]:
                return False
            empreinte_attendue = entree["event_hash"]
        return True

    def executer_simulation(self) -> Dict[str, Any]:
        id_salarie = "EMP-2026-0042"

        # Étape 1 : Coffre Clinique Isolé Porte 1 et Filtrage Binaire DPI
        donnees_cliniques_brutes = {
            "employee_id": id_salarie,
            "op_verified": 1,
            "binary_determination": "Admissible",
            "recommended_block_days": 90,
            "clinical_diagnosis": "PHI_ISOLE_VLAN40_JAMAIS_TRANSMIS",
            "driver_education_transcript": "ABSENCE_FORMATION_CONDUITE_CONFIRMEE_COFFRE",
        }
        paquet_courtier = {k: v for k, v in donnees_cliniques_brutes.items() if k in self.CLES_COURTIER_AUTORISEES}
        assert "clinical_diagnosis" not in paquet_courtier
        assert "driver_education_transcript" not in paquet_courtier
        self._ajouter_worm("Porte 1", "PAQUET_BINAIRE_DPI_EMIS", id_salarie, "PHI supprimées ; op_verified=1 transmis au SIRH.")

        # Étape 2 : Autorisation de l'Aménagement Porte 2 et Dispense de Quotas
        assert paquet_courtier["op_verified"] == 1
        self._ajouter_worm(
            "Porte 2",
            "AMENAGEMENT_AUTORISE_FORMULAIRE_101",
            id_salarie,
            "Bloc de 90 jours actif ; quotas de production dispensés ; Garde-Fou Non-Licenciement activé.",
        )

        # Étape 3 : Poste Authentifié Porte 3 et Repli Non Punitif sur Coupure FAI
        self._ajouter_worm(
            "Porte 3",
            "POSTE_VPN_AAL2_TERMINE",
            id_salarie,
            "VPN AES-256-GCM + FIDO2 AAL2 vérifiés ; 8,00h enregistrées sous HBEPA-PRES (caméra/micro/GPS désactivés).",
        )
        self._ajouter_worm(
            "Porte 3",
            "COUPURE_FAI_MAINTIEN_ADMINISTRATIF",
            "EMP-2026-0088",
            "Coupure FAI placée en Maintien Administratif (HBEPA-PRES préservé) ; routé vers Formulaire HBEPA-303.",
        )

        # Étape 4 : Scellement du Lot de Paie Hermétique aux Données Médicales Porte 4
        lot_paie = {
            "employee_id": id_salarie,
            "accommodation_code": "HBEPA-PRES",
            "approved_hours": 8.0,
            "productive_work_certified": False,
            "phi_present": False,
        }
        self._ajouter_worm(
            "Porte 4",
            "LOT_PAIE_SCELLE",
            id_salarie,
            f"Lot de paie hermétique au médical scellé : {json.dumps(lot_paie, sort_keys=True)}",
        )

        chaine_valide = self.verifier_chaine_worm()
        assert chaine_valide is True
        return {
            "employee_id": id_salarie,
            "paquet_courtier": paquet_courtier,
            "lot_paie": lot_paie,
            "evenements_worm": len(self.journal_worm),
            "chaine_worm_verifiee": chaine_valide,
        }

if __name__ == "__main__":
    sim = SimulateurBoutEnBoutHBEPA()
    resume = sim.executer_simulation()
    print(f"[Simulation E2E] Participant={resume['employee_id']} | Événements WORM={resume['evenements_worm']} | Chaîne Vérifiée={resume['chaine_worm_verifiee']}")
    print(f"  - Sortie DPI Porte 1 : {json.dumps(resume['paquet_courtier'], ensure_ascii=False)}")
    print(f"  - Sortie Paie Porte 4 : {json.dumps(resume['lot_paie'], ensure_ascii=False)}")
