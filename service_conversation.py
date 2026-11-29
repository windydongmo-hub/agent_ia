from unbenannt7 import Agent
from unbenannt9 import Memoire

class ServiceConversation:
    def __init__(self ,memoire):
        self.memoire = memoire

    def envoyer_message(self,  modele, conversation_id, utilisateur_id, message):
     nom_utilisateur =  self.memoire.obtenir_nom_utilisateur(utilisateur_id)
     if conversation_id is None:       
       # utilisateur_id= utilisateur_id
        titre=f"Conversation avec {nom_utilisateur}"
        conversation_id = self.memoire.creer_conversation(utilisateur_id , titre)
     elif not self.memoire.conversation_existe(
       conversation_id,
       utilisateur_id  ):
                      
       raise ValueError(
        "Cette conversation n'existe pas ou ne vous appartient pas."
        )
     agent = Agent(
        nom_utilisateur,
        modele,
        self.memoire,
        conversation_id,
        utilisateur_id
    )

     agent.charger_conversation()
     agent.discuter(message)

     reponse = agent.executer()

     return {
        "conversation_id": conversation_id,
        "reponse": reponse
    }