-- ============================================================================
-- annulation_base_donnees.sql
-- Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
-- Script Sécurisé d'Annulation de Transaction et de Migration (PostgreSQL / SQL)
--
-- Architecte principale : Anna Rashae Adamina
-- Série DOI Zenodo : 10.5281/zenodo.24848159 | 10.5281/zenodo.24776986 (v7.0)
--
-- GARDE-FOUS OBLIGATOIRES DE GOUVERNANCE :
-- 1. NE VIDE NI NE SUPPRIME JAMAIS le journal d'audit WORM (immutable_audit_log).
-- 2. NE SUPPRIME JAMAIS les profils actifs (accommodation_profiles) ni ne rompt le contrat.
-- 3. Ajoute un événement d'audit inviolable avant toute validation (COMMIT).
-- ============================================================================

BEGIN;

-- 1. Contrôle de garde-fou : Interrompre si immutable_audit_log est absent
DO $$
BEGIN
    IF NOT EXISTS (
        SELECT 1
        FROM information_schema.tables
        WHERE table_name = 'immutable_audit_log'
    ) THEN
        RAISE EXCEPTION 'HBEPA_WORM_AUDIT_MISSING : Annulation interrompue pour protéger la piste de conformité.';
    END IF;
END $$;

-- 2. Signaler les pointages incomplets sans altérer les heures vérifiées HBEPA-PRES
UPDATE timekeeping_entries
SET
    flagged_for_review = TRUE
WHERE
    labor_classification_code = 'HBEPA-PRES'
    AND clock_out_utc IS NULL
    AND clock_in_utc < (NOW() AT TIME ZONE 'UTC' - INTERVAL '24 hours');

-- 3. Basculer les transitions en cours vers le Maintien Administratif (Grâce de 14 jours)
-- (Applique le garde-fou contre le licenciement : aucune suppression ni rupture)
UPDATE accommodation_profiles
SET
    accommodation_status = 'Periode_Grace_14j'
WHERE
    accommodation_status = 'En_Attente_Examen_Interactif'
    AND review_date_utc >= (NOW() AT TIME ZONE 'UTC' - INTERVAL '14 days');

-- 4. Supprimer uniquement les vues temporaires de prévisualisation (Préserve tables et journaux WORM)
DROP VIEW IF EXISTS vw_hbepa_staging_payroll_preview;
DROP VIEW IF EXISTS vw_hbepa_temp_session_diagnostics;

-- 5. Enregistrer obligatoirement l'événement d'annulation dans le journal WORM en ajout seul
INSERT INTO immutable_audit_log (
    event_id,
    timestamp_utc,
    gate,
    actor_role,
    action,
    previous_hash,
    event_hash
)
SELECT
    gen_random_uuid(),
    NOW() AT TIME ZONE 'UTC',
    'Porte 3 - Gouvernance Base de Données',
    'Administrateur Base de Données (RBAC)',
    'ANNULATION_SECURISEE_SCHEMA_EXECUTEE',
    COALESCE(
        (SELECT event_hash FROM immutable_audit_log ORDER BY timestamp_utc DESC LIMIT 1),
        REPEAT('0', 64)
    ),
    encode(
        digest(
            'ANNULATION_SECURISEE_SCHEMA_EXECUTEE|' || (NOW() AT TIME ZONE 'UTC')::TEXT,
            'sha256'
        ),
        'hex'
    );

COMMIT;
