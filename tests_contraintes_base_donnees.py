"""
tests_contraintes_base_donnees.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Suite Automatisée de Tests des Contraintes SQL, Pare-Feu Binaire et Immuabilité WORM

Exécute une vérification SQL en direct via le moteur intégré sqlite3 de Python :
1. Vérifie les contraintes binaires op_verified IN (0, 1) et les blocs fixes (30, 60, 90) jours.
2. Vérifie le code de paie HBEPA-PRES et l'interdiction de fausse certification productive.
3. Vérifie que les déclencheurs WORM BEFORE UPDATE / BEFORE DELETE bloquent toute
   modification ou suppression dans immutable_audit_log.
"""

from datetime import datetime, timezone
import hashlib
import sqlite3
import unittest
import uuid

INSTRUCTIONS_DDL = """
CREATE TABLE accommodation_profiles (
    profile_id TEXT PRIMARY KEY,
    employee_id TEXT UNIQUE NOT NULL,
    op_verified INTEGER NOT NULL CHECK (op_verified IN (0, 1)),
    evaluation_interval_days INTEGER NOT NULL CHECK (evaluation_interval_days IN (30, 60, 90)),
    production_duties_exempt INTEGER NOT NULL DEFAULT 1 CHECK (production_duties_exempt = 1)
);

CREATE TABLE timekeeping_entries (
    entry_id TEXT PRIMARY KEY,
    employee_id TEXT NOT NULL,
    labor_classification_code TEXT NOT NULL DEFAULT 'HBEPA-PRES' CHECK (
        labor_classification_code = 'HBEPA-PRES'
    ),
    hours_logged REAL NOT NULL CHECK (hours_logged >= 0),
    productive_work_certified INTEGER NOT NULL DEFAULT 0 CHECK (
        productive_work_certified = 0
    )
);

CREATE TABLE immutable_audit_log (
    event_id TEXT PRIMARY KEY,
    timestamp_utc TEXT NOT NULL,
    action TEXT NOT NULL,
    previous_hash TEXT NOT NULL,
    event_hash TEXT UNIQUE NOT NULL
);

CREATE TRIGGER trg_empecher_modification_audit
BEFORE UPDATE ON immutable_audit_log
BEGIN
    SELECT RAISE(ABORT, 'HBEPA_WORM_VIOLATION : immutable_audit_log est strictement en ajout seul.');
END;

CREATE TRIGGER trg_empecher_suppression_audit
BEFORE DELETE ON immutable_audit_log
BEGIN
    SELECT RAISE(ABORT, 'HBEPA_WORM_VIOLATION : les enregistrements immutable_audit_log sont ineffaçables.');
END;
"""

class TestContraintesBaseHBEPA(unittest.TestCase):
    """Vérifie les invariants SQL de confidentialité, conformité FLSA et inviolabilité WORM."""

    def setUp(self) -> None:
        self.conn = sqlite3.connect(":memory:")
        self.conn.executescript(INSTRUCTIONS_DDL)

    def tearDown(self) -> None:
        self.conn.close()

    def test_insertion_valide_amenagement_et_pointage(self) -> None:
        self.conn.execute(
            "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
            (str(uuid.uuid4()), "EMP-2026-0042", 1, 90, 1),
        )
        self.conn.execute(
            "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
            (str(uuid.uuid4()), "EMP-2026-0042", "HBEPA-PRES", 8.0, 0),
        )
        ligne = self.conn.execute(
            "SELECT labor_classification_code, productive_work_certified FROM timekeeping_entries"
        ).fetchone()
        self.assertEqual(ligne, ("HBEPA-PRES", 0))

    def test_rejette_valeur_non_binaire_et_duree_bloc_invalide(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0088", 2, 90, 1),
            )
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO accommodation_profiles VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0089", 1, 45, 1),
            )

    def test_rejette_fausse_certification_travail_productif(self) -> None:
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0042", "HBEPA-PRES", 8.0, 1),
            )
        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "INSERT INTO timekeeping_entries VALUES (?, ?, ?, ?, ?)",
                (str(uuid.uuid4()), "EMP-2026-0042", "PROD-STD", 8.0, 0),
            )

    def test_declencheurs_worm_bloquent_modification_et_suppression(self) -> None:
        ev_id = str(uuid.uuid4())
        ts = datetime.now(timezone.utc).isoformat()
        prev_h = "0" * 64
        ev_h = hashlib.sha256(f"{ev_id}|{ts}|{prev_h}".encode("utf-8")).hexdigest()

        self.conn.execute(
            "INSERT INTO immutable_audit_log VALUES (?, ?, ?, ?, ?)",
            (ev_id, ts, "POINTAGE_ARRIVEE_VPN_MFA_AUTHENTIFIE", prev_h, ev_h),
        )

        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "UPDATE immutable_audit_log SET action = 'ACTION_ALTEREE' WHERE event_id = ?",
                (ev_id,),
            )

        with self.assertRaises(sqlite3.IntegrityError):
            self.conn.execute(
                "DELETE FROM immutable_audit_log WHERE event_id = ?",
                (ev_id,),
            )

if __name__ == "__main__":
    unittest.main(verbosity=2)
