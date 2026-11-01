from unbenannt7 import Agent
from unbenannt9 import Memoire

class ServiceConversation:
    def __init__(self ,memoire):
        self.memoire = memoire

    def envoyer_message(self, nom, modele, conversation_id, message):

        agent = Agent(
            nom,
            modele,
            self.memoire,
            conversation_id
            )
        agent.charger_conversation()
        agent.discuter(message)
        reponse = agent.executer()
        return reponse