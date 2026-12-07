"""
tests_pipeline_integration.py
Aménagement pour la Préservation de l'Emploi à Domicile (HBEPA)
Suite de Tests d'Intégration de Bout en Bout Inter-Modules

Vérifie conjointement l'ensemble des modules Python HBEPA via unittest :
1. serveur_rappel_clinique_simule : Contrôle le filtrage binaire DPI Porte 1 -> Porte 2.
2. traitement_portes_validation_hbepa : Contrôle la validation par lots sur les 4 portes.
3. traitement_evenements_deconnexion_hbepa : Contrôle le Maintien Administratif sur coupure FAI.
4. rapprochement_hebdomadaire : Contrôle le lotissement FLSA HBEPA-PRES et les reprises.
5. cron_nettoyage_base_donnees et simuler_session_bout_en_bout : Contrôle la grâce de 14 jours,
   l'effacement cryptographique HSM et l'intégrité SHA-256 de la chaîne WORM.
"""

from datetime import datetime, timedelta, timezone
import unittest

from cron_nettoyage_base_donnees import (
    CronNettoyageBaseHBEPA,
    EnregistrementBlocAmenagement,
    EntreeCoffreClinique,
    JetonEphemereCourtier,
)
from rapprochement_hebdomadaire import EnregistrementPosteHebdo, MoteurRapprochementHebdoFLSA
from serveur_rappel_clinique_simule import executer_auto_test as executer_test_courtier
from simuler_session_bout_en_bout import SimulateurBoutEnBoutHBEPA
from traitement_evenements_deconnexion_hbepa import (
    EvenementDeconnexionVPN,
    ProcesseurDeconnexionHBEPA,
)
from traitement_portes_validation_hbepa import EntreeCandidatPortes, ProcesseurLotPortesHBEPA

class TestPipelineIntegrationHBEPA(unittest.TestCase):
    """Vérification de bout en bout entre pare-feu clinique, portes, déconnexions et paie."""

    def test_01_pare_feu_binaire_courtier_clinique(self) -> None:
        code_statut, charge = executer_test_courtier()
        self.assertEqual(code_statut, 200)
        self.assertEqual(charge["op_verified"], 1)
        self.assertEqual(charge["binary_determination"], "Admissible")
        self.assertNotIn("clinical_diagnosis", charge)

    def test_02_validation_cohorte_multi_portes(self) -> None:
        processeur = ProcesseurLotPortesHBEPA()
        cohorte = [
            EntreeCandidatPortes("EMP-2026-0042", True, False, True, "NIST-800-63-AAL2", True, 8.0),
            EntreeCandidatPortes("EMP-2026-0088", True, False, True, "AUCUN", False, 8.0),
        ]
        resultats = processeur.traiter_lot(cohorte)
        self.assertEqual(resultats[0].code_paie_porte4, "HBEPA-PRES")
        self.assertEqual(resultats[0].heures_hbepa_pres_approuvees, 8.0)
        self.assertFalse(resultats[0].travail_productif_certifie)
        self.assertEqual(resultats[1].code_paie_porte4, "EN_ATTENTE_EXAMEN_BIENVEILLANT")

    def test_03_deconnexion_non_punitive_et_rapprochement_flsa(self) -> None:
        maintenant = datetime.now(timezone.utc)
        proc_deco = ProcesseurDeconnexionHBEPA()
        decisions = proc_deco.traiter_evenements(
            [EvenementDeconnexionVPN("DISC-101", "EMP-2026-0088", "VPN-999", "COUPURE_FAI", maintenant, True)]
        )
        self.assertEqual(decisions[0].statut_maintien_paie, "Maintien_Administratif_HBEPA_PRES_Preserve")
        self.assertTrue(decisions[0].rupture_automatique_bloquee)

        moteur = MoteurRapprochementHebdoFLSA(max_tentatives=2, delai_base_secondes=0.001)
        postes = [
            EnregistrementPosteHebdo("S1", "EMP-2026-0042", "2026-12-07", 8.0, True, True, True),
            EnregistrementPosteHebdo("S2", "EMP-2026-0088", "2026-12-07", 8.0, False, True, True),
        ]
        lot = moteur.rapprocher_semaine("2026-12-11", postes)
        self.assertTrue(moteur.transmettre_lot_avec_reprise("2026-12-11", lot, simuler_instabilite=True))
        self.assertEqual(lot[0].heures_hbepa_pres_verifiees, 8.0)
        self.assertEqual(lot[1].entrees_en_attente_examen, ["S2"])

    def test_04_periode_grace_j14_et_chaine_worm_bout_en_bout(self) -> None:
        maintenant = datetime.now(timezone.utc)
        cron = CronNettoyageBaseHBEPA()
        blocs = [EnregistrementBlocAmenagement("EMP-2026-0088", 60, maintenant - timedelta(days=1), "Autorisé")]
        jetons = [JetonEphemereCourtier("TOK-1", "EMP-2026-0042", maintenant, echange_termine=True)]
        coffre = [EntreeCoffreClinique("V-1", "EMP-2025-0011", maintenant - timedelta(days=1), "deadbeef")]

        cron.evaluer_recertification_j14(blocs, maintenant)
        restants = cron.purger_jetons_ephemeres(jetons, maintenant)
        cron.purger_dossiers_cliniques_expires(coffre, maintenant)

        self.assertEqual(blocs[0].statut, "Periode_Grace_14j")
        self.assertEqual(len(restants), 0)
        self.assertTrue(coffre[0].efface)

        sim = SimulateurBoutEnBoutHBEPA()
        resume = sim.executer_simulation()
        self.assertTrue(resume["chaine_worm_verifiee"])

if __name__ == "__main__":
    unittest.main(verbosity=2)
