from types import SimpleNamespace

from agent import Agent


class FausseMemoire:
    def rechercher(self, nom, mot):
        return [("Bob apprend docker",)]


def creer_appel(nom, arguments):
    return SimpleNamespace(
        function=SimpleNamespace(name=nom, arguments=arguments)
    )


def test_outil_inconnu_est_refuse():
    agent = Agent("Bob", "modele", FausseMemoire(), 1, 1)

    resultat = agent.execution_outil(creer_appel("inconnu", "{}"))

    assert "ne se trouve pas" in resultat

def test_arguments_non_json_sont_refuses():
    agent = Agent("Bob", "modele", FausseMemoire(), 1, 1)

    resultat = agent.execution_outil(creer_appel("rechercher", "pas du json"))

    assert "invalid" in resultat


def test_parametre_manquant_est_refuse():
    agent = Agent("Bob", "modele", FausseMemoire(), 1, 1)

    resultat = agent.execution_outil(creer_appel("rechercher", "{}"))

    assert f" the required parameter mot  missing"  in resultat

def test_appel_valide_qui_renvoie_ce_que_donne_la_memoire():
    agent = Agent("Bob", "modele", FausseMemoire(), 1, 1)

    resultat = agent.execution_outil(creer_appel("rechercher", '{"mot":"docker"}'))

    assert   resultat == [("Bob apprend docker",)]
