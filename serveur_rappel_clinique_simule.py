"""
serveur_rappel_clinique_simule.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Serveur HTTP Sandbox du Coffre Clinique Porte 1 et du Courtier Binaire DPI

Met en œuvre le contrat du Pare-Feu Opérationnel de Données (specification_api.md) :
1. Reçoit les certifications cliniques minimales sur POST /v1/clinical/evaluations
   dans un coffre isolé VLAN-40 en mémoire (jamais exposé en aval).
2. Expose GET /v1/broker/eligibility/{employee_id}, appliquant un filtre par
   inspection approfondie des paquets (DPI) qui supprime tout champ diagnostique
   ou scolaire et renvoie STRICTEMENT {"employee_id", "op_verified",
   "binary_determination", "recommended_block_days", "evaluated_at_utc"}.
3. Inclut un mode autonome d'auto-test utilisant uniquement la bibliothèque standard.
"""

from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, HTTPServer
from typing import Any, Dict, Tuple
import hashlib
import json
import sys
import threading
import urllib.request

SCHEMA_COURTIER_AUTORISE = {
    "employee_id",
    "op_verified",
    "binary_determination",
    "recommended_block_days",
    "evaluated_at_utc",
}

COFFRE_CLINIQUE_ISOLE: Dict[str, Dict[str, Any]] = {}

def appliquer_filtre_binaire_dpi(employee_id: str, dossier: Dict[str, Any]) -> Dict[str, Any]:
    """
    Filtre sortant par inspection approfondie des paquets (DPI) :
    Supprime les diagnostics bruts, notes cliniques et relevés scolaires,
    émettant strictement le schéma binaire plat autorisé vers la Zone 2 (SIRH).
    """
    est_admissible = bool(dossier.get("has_qualifying_condition")) and not bool(
        dossier.get("driver_education_completed", False)
    )
    sortie_brute = {
        "employee_id": employee_id,
        "op_verified": 1 if est_admissible else 0,
        "binary_determination": "Admissible" if est_admissible else "Informations supplémentaires requises",
        "recommended_block_days": int(dossier.get("recommended_block_days", 90)),
        "evaluated_at_utc": dossier.get("evaluated_at_utc"),
        # Champs cliniques internes intentionnellement filtrés ci-dessous :
        "clinical_diagnosis": dossier.get("clinical_diagnosis"),
        "driver_education_transcript_hash": dossier.get("transcript_hash"),
    }
    return {k: v for k, v in sortie_brute.items() if k in SCHEMA_COURTIER_AUTORISE}

class GestionnaireCourtierCliniqueHBEPA(BaseHTTPRequestHandler):
    """Gestionnaire HTTP appliquant le Pare-Feu Opérationnel de Données Porte 1 -> Porte 2."""

    def _envoyer_json(self, code_statut: int, charge: Dict[str, Any]) -> None:
        corps = json.dumps(charge, indent=2, ensure_ascii=False).encode("utf-8")
        self.send_response(code_statut)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(corps)))
        self.send_header("X-HBEPA-Firewall", "DPI-Binary-Enforced")
        self.end_headers()
        self.wfile.write(corps)

    def log_message(self, format: str, *args: Any) -> None:
        return  # Désactive les journaux HTTP sur stderr lors des tests CI

    def do_POST(self) -> None:
        if self.path != "/v1/clinical/evaluations":
            self._envoyer_json(404, {"error": "HBEPA_ENDPOINT_NOT_FOUND"})
            return

        taille_contenu = int(self.headers.get("Content-Length", 0))
        corps_brut = self.rfile.read(taille_contenu).decode("utf-8")
        donnees = json.loads(corps_brut)
        employee_id = donnees.get("employee_id", "").strip()
        if not employee_id:
            self._envoyer_json(400, {"error": "HBEPA_MISSING_EMPLOYEE_ID"})
            return

        empreinte_releve = hashlib.sha256(
            str(donnees.get("driver_education_notes", "")).encode("utf-8")
        ).hexdigest()

        COFFRE_CLINIQUE_ISOLE[employee_id] = {
            "has_qualifying_condition": bool(donnees.get("has_qualifying_condition", False)),
            "driver_education_completed": bool(donnees.get("driver_education_completed", False)),
            "recommended_block_days": int(donnees.get("recommended_block_days", 90)),
            "clinical_diagnosis": donnees.get("clinical_diagnosis", "PHI_MASQUE"),
            "transcript_hash": empreinte_releve,
            "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        }
        self._envoyer_json(
            201,
            {
                "status": "CONSERVE_DANS_COFFRE_ISOLE_VLAN40",
                "employee_id": employee_id,
                "phi_exposed_to_hris": False,
            },
        )

    def do_GET(self) -> None:
        prefixe = "/v1/broker/eligibility/"
        if not self.path.startswith(prefixe):
            self._envoyer_json(404, {"error": "HBEPA_ENDPOINT_NOT_FOUND"})
            return

        employee_id = self.path[len(prefixe) :].strip()
        dossier = COFFRE_CLINIQUE_ISOLE.get(employee_id)
        if not dossier:
            self._envoyer_json(
                200,
                {
                    "employee_id": employee_id,
                    "op_verified": 0,
                    "binary_determination": "Informations supplémentaires requises",
                    "recommended_block_days": 0,
                    "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
                },
            )
            return

        charge_filtree = appliquer_filtre_binaire_dpi(employee_id, dossier)
        assert set(charge_filtree.keys()) == SCHEMA_COURTIER_AUTORISE
        self._envoyer_json(200, charge_filtree)

def executer_auto_test() -> Tuple[int, Dict[str, Any]]:
    """Démarre un serveur HTTP local éphémère, soumet des PHI et vérifie le filtrage DPI."""
    serveur = HTTPServer(("127.0.0.1", 0), GestionnaireCourtierCliniqueHBEPA)
    port = serveur.server_address[1]
    fil = threading.Thread(target=serveur.serve_forever, daemon=True)
    fil.start()

    try:
        url_base = f"http://127.0.0.1:{port}"
        charge_clinique = json.dumps(
            {
                "employee_id": "EMP-2026-0042",
                "has_qualifying_condition": True,
                "driver_education_completed": False,
                "recommended_block_days": 90,
                "clinical_diagnosis": "DIAGNOSTIC_SENSIBLE_NE_DOIT_PAS_FUITER",
                "driver_education_notes": "Relevé secondaire confirmant aucune formation conduite",
            }
        ).encode("utf-8")

        req_post = urllib.request.Request(
            f"{url_base}/v1/clinical/evaluations",
            data=charge_clinique,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req_post) as resp_post:
            assert resp_post.status == 201

        with urllib.request.urlopen(f"{url_base}/v1/broker/eligibility/EMP-2026-0042") as resp_get:
            donnees_courtier = json.loads(resp_get.read().decode("utf-8"))
            assert "clinical_diagnosis" not in donnees_courtier
            assert "driver_education_transcript_hash" not in donnees_courtier
            assert donnees_courtier["op_verified"] == 1
            assert donnees_courtier["binary_determination"] == "Admissible"
            return resp_get.status, donnees_courtier
    finally:
        serveur.shutdown()
        serveur.server_close()

if __name__ == "__main__":
    if "--serve" in sys.argv:
        srv = HTTPServer(("127.0.0.1", 8080), GestionnaireCourtierCliniqueHBEPA)
        print("[Courtier HBEPA] En écoute sur http://127.0.0.1:8080 (Filtre Binaire DPI Actif)")
        srv.serve_forever()
    else:
        statut, resultat = executer_auto_test()
        print(f"[Auto-Test Courtier HBEPA] HTTP {statut} | Charge Binaire DPI : {json.dumps(resultat, ensure_ascii=False)}")
