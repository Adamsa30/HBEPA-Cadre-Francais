"""
banc_performance_hbepa.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Banc d'Essai de Débit, Latence du Pare-Feu DPI et Chaîne d'Audit SHA-256

Évalue les performances des opérations critiques HBEPA avec la bibliothèque standard :
1. Débit et latence du filtrage binaire par inspection approfondie (DPI) Porte 1 -> Porte 2.
2. Latence de scellement cryptographique SHA-256 des événements d'audit WORM (Portes 3/4).
3. Débit de sérialisation hebdomadaire des lots de paie HBEPA-PRES conformes FLSA.
"""

from datetime import datetime, timezone
from typing import Any, Dict, List
import hashlib
import json
import statistics
import time
import uuid

CLES_COURTIER_AUTORISEES = {
    "employee_id",
    "op_verified",
    "binary_determination",
    "recommended_block_days",
    "evaluated_at_utc",
}

def filtrer_enregistrement_dpi(enregistrement: Dict[str, Any]) -> Dict[str, Any]:
    """Supprime les champs cliniques PHI et émet strictement le schéma binaire à 5 clés."""
    return {k: v for k, v in enregistrement.items() if k in CLES_COURTIER_AUTORISEES}

def executer_banc_performance(iterations: int = 2500) -> Dict[str, Any]:
    """Exécute les mesures déterministes de latence et débit sur les portes HBEPA."""
    charge_brute_test = {
        "employee_id": "EMP-2026-0042",
        "op_verified": 1,
        "binary_determination": "Admissible",
        "recommended_block_days": 90,
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
        "clinical_diagnosis": "CHAMP_PHI_MASQUE",
        "driver_education_transcript": "CHAMP_RELEVE_MASQUE",
    }

    # 1. Mesure du filtrage binaire DPI Porte 1 -> Porte 2
    latences_dpi_us: List[float] = []
    for _ in range(iterations):
        t0 = time.perf_counter()
        filtre = filtrer_enregistrement_dpi(charge_brute_test)
        t1 = time.perf_counter()
        assert len(filtre) == 5
        latences_dpi_us.append((t1 - t0) * 1_000_000)

    # 2. Mesure du scellement cryptographique SHA-256 des journaux WORM
    latences_audit_us: List[float] = []
    empreinte_prec = "0" * 64
    for idx in range(iterations):
        t0 = time.perf_counter()
        charge_evenement = json.dumps(
            {
                "event_id": str(uuid.uuid4()),
                "seq": idx,
                "employee_id": "EMP-2026-0042",
                "labor_code": "HBEPA-PRES",
                "productive_work_certified": False,
                "prev_hash": empreinte_prec,
            },
            sort_keys=True,
        )
        empreinte_prec = hashlib.sha256(charge_evenement.encode("utf-8")).hexdigest()
        t1 = time.perf_counter()
        latences_audit_us.append((t1 - t0) * 1_000_000)

    duree_totale_sec = sum(latences_audit_us) / 1_000_000
    ops_par_sec = round(iterations / duree_totale_sec, 1) if duree_totale_sec > 0 else 0.0

    return {
        "iterations": iterations,
        "latence_moyenne_dpi_us": round(statistics.mean(latences_dpi_us), 3),
        "latence_p95_dpi_us": round(sorted(latences_dpi_us)[int(iterations * 0.95)], 3),
        "latence_moyenne_sha256_us": round(statistics.mean(latences_audit_us), 3),
        "latence_p95_sha256_us": round(sorted(latences_audit_us)[int(iterations * 0.95)], 3),
        "debit_chaine_audit_ops_sec": ops_par_sec,
        "prefixe_empreinte_finale": empreinte_prec[:16],
    }

if __name__ == "__main__":
    metriques = executer_banc_performance(iterations=2500)
    print(f"[Banc Performance HBEPA] Itérations : {metriques['iterations']}")
    print(
        f"  - Filtre Binaire DPI Porte 1 : moyenne={metriques['latence_moyenne_dpi_us']} us | "
        f"p95={metriques['latence_p95_dpi_us']} us"
    )
    print(
        f"  - Scellement Audit SHA-256 Portes 3/4 : moyenne={metriques['latence_moyenne_sha256_us']} us | "
        f"p95={metriques['latence_p95_sha256_us']} us ({metriques['debit_chaine_audit_ops_sec']} ops/sec)"
    )
