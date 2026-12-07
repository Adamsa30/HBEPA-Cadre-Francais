-- ============================================================================
-- schema_base_donnees.sql
-- Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
-- Schéma DDL PostgreSQL / ANSI SQL avec Isolation VLAN et Clinique
--
-- Architecte principale : Anna Rashae Adamina
-- Série DOI Zenodo : 10.5281/zenodo.24848159 | 10.5281/zenodo.24776986 (v7.0)
--
-- GARDE-FOUS ARCHITECTURAUX :
-- 1. Séparation logique des schémas entre Zone 3 (hbepa_coffre_clinique) et
--    Zone 2 (hbepa_coeur_entreprise) sans AUCUNE clé étrangère inter-zones.
-- 2. Contraintes binaires strictes sur le routage Porte 1 -> Porte 2.
-- 3. Déclencheur WORM interdisant toute modification/suppression sur immutable_audit_log.
-- ============================================================================

CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Schémas logiques distincts reflétant VLAN-40 (Clinique) et VLAN-20 (Entreprise)
CREATE SCHEMA IF NOT EXISTS hbepa_coffre_clinique;
CREATE SCHEMA IF NOT EXISTS hbepa_coeur_entreprise;

-- ============================================================================
-- ZONE 3 (VLAN-40 COFFRE CLINIQUE CLOISONNÉ) : Soumissions Cliniques Porte 1
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_coffre_clinique.clinical_submissions (
    vault_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) NOT NULL,
    has_qualifying_condition BOOLEAN NOT NULL,
    functional_limitations_summary BYTEA NOT NULL, -- Texte chiffré AES-256 (clé HSM)
    driver_education_completed BOOLEAN NOT NULL,
    expected_duration_days INTEGER NOT NULL CHECK (expected_duration_days IN (30, 60, 90)),
    binary_determination VARCHAR(48) NOT NULL CHECK (
        binary_determination IN ('Admissible', 'Informations supplémentaires requises', 'Non admissible')
    ),
    created_at_utc TIMESTAMPTZ NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),
    retention_expires_utc TIMESTAMPTZ NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_clinique_employee_id
    ON hbepa_coffre_clinique.clinical_submissions (employee_id);

-- ============================================================================
-- ZONE 2 (VLAN-20 SIRH CENTRAL) : Profils d'Aménagement Porte 2 (Hermétique)
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_coeur_entreprise.accommodation_profiles (
    profile_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) UNIQUE NOT NULL,
    op_verified SMALLINT NOT NULL CHECK (op_verified IN (0, 1)),
    accommodation_status VARCHAR(40) NOT NULL CHECK (
        accommodation_status IN (
            'Autorisé',
            'Periode_Grace_14j',
            'En_Pause_Anomalie',
            'En_Attente_Examen_Interactif',
            'Termine'
        )
    ),
    approved_start_time TIME NOT NULL,
    approved_end_time TIME NOT NULL,
    time_zone VARCHAR(64) NOT NULL DEFAULT 'America/Indiana/Indianapolis',
    evaluation_interval_days INTEGER NOT NULL CHECK (evaluation_interval_days IN (30, 60, 90)),
    effective_date_utc TIMESTAMPTZ NOT NULL,
    review_date_utc TIMESTAMPTZ NOT NULL,
    production_duties_exempt BOOLEAN NOT NULL DEFAULT TRUE
);

-- ============================================================================
-- ZONE 2 (VLAN-20 POINTAGE) : Relevés Authentifiés de Présence Porte 3
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_coeur_entreprise.timekeeping_entries (
    entry_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    employee_id VARCHAR(32) NOT NULL,
    vpn_session_id VARCHAR(64) NOT NULL,
    mfa_assurance_level VARCHAR(32) NOT NULL CHECK (
        mfa_assurance_level IN ('NIST-800-63-AAL2', 'NIST-800-63-AAL3')
    ),
    clock_in_utc TIMESTAMPTZ NOT NULL,
    clock_out_utc TIMESTAMPTZ NULL,
    labor_classification_code VARCHAR(32) NOT NULL DEFAULT 'HBEPA-PRES' CHECK (
        labor_classification_code = 'HBEPA-PRES'
    ),
    hours_logged NUMERIC(5, 2) NOT NULL DEFAULT 0.00 CHECK (hours_logged >= 0),
    productive_work_certified BOOLEAN NOT NULL DEFAULT FALSE CHECK (
        productive_work_certified = FALSE
    ),
    flagged_for_review BOOLEAN NOT NULL DEFAULT FALSE
);

CREATE INDEX IF NOT EXISTS idx_pointage_employee_id
    ON hbepa_coeur_entreprise.timekeeping_entries (employee_id);

-- ============================================================================
-- ZONE 2 (VLAN-20 SIEM WORM) : Journal d'Audit Inviolable SHA-256
-- ============================================================================
CREATE TABLE IF NOT EXISTS hbepa_coeur_entreprise.immutable_audit_log (
    event_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    timestamp_utc TIMESTAMPTZ NOT NULL DEFAULT (NOW() AT TIME ZONE 'UTC'),
    gate VARCHAR(48) NOT NULL,
    actor_role VARCHAR(64) NOT NULL,
    action VARCHAR(64) NOT NULL,
    previous_hash CHAR(64) NOT NULL,
    event_hash CHAR(64) UNIQUE NOT NULL
);

CREATE OR REPLACE FUNCTION hbepa_coeur_entreprise.empecher_mutation_audit()
RETURNS TRIGGER AS $$
BEGIN
    RAISE EXCEPTION 'HBEPA_WORM_VIOLATION : immutable_audit_log est strictement en ajout seul.';
END;
$$ LANGUAGE plpgsql;

DROP TRIGGER IF EXISTS trg_empecher_mutation_audit
    ON hbepa_coeur_entreprise.immutable_audit_log;

CREATE TRIGGER trg_empecher_mutation_audit
    BEFORE UPDATE OR DELETE ON hbepa_coeur_entreprise.immutable_audit_log
    FOR EACH ROW EXECUTE FUNCTION hbepa_coeur_entreprise.empecher_mutation_audit();
