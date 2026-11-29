# -*- coding: utf-8 -*-
"""
Created on Tue Aug 25 18:15:10 2026

@author: windy
"""

from dotenv import load_dotenv
import os

load_dotenv()

cle = os.environ["OPENROUTER_API_KEY"]
import time
import json
from openai import OpenAI
import os
import unbenannt9


# ============================================================
# CONFIGURATION DE L'API
# ============================================================

cle = os.environ["OPENROUTER_API_KEY"]




# ============================================================
# CLASSE AGENT
# ============================================================

class Agent:

    def __init__(self, nom, modele , memoire, conversation_id , utilisateur_id):

        self.nom = nom
        self.modele = modele

        self.memoire = memoire
        self.utilisateur_id = utilisateur_id
        self.conversation_id = conversation_id
        self.conversation = [] 
        self.client =  OpenAI(
    api_key=cle,
    base_url="https://openrouter.ai/api/v1"
)

        self.outils = {
    "rechercher": {
        "fonction": self.chercher,
        "description": "Recherche une information",
        "parameters": {
            "type": "object",
            "properties": {
                "mot": {
                    "type": "string",
                    "description": "Le mot ou le nom à rechercher dans la mémoire"
                }
            },
            "required": ["mot"]
        }
    },

    "retenir": {
        "fonction": self.recevoir_et_retenir,
        "description": "Retient une information importante",
        "parameters": {
            "type": "object",
            "properties": {
                "message": {
                    "type": "string",
                    "description": "Le message important à mémoriser"
                }
            },
            "required": ["message"]
        }
    },

    "supprimer": {
        "fonction": self.effacer_memoire,
        "description": "Supprime une mémoire appartenant à cet agent à partir de son identifiant.",
        "parameters": {
            "type": "object",
            "properties": {
                "memoire_id": {
                    "type": "integer",
                    "description": "Identifiant de la mémoire à supprimer"
                }
            },
            "required": ["memoire_id"]
        }
    }
}


    # ========================================================
    # TRANSFORMER NOS OUTILS POUR LE LLM
    # ========================================================

    def obtenir_outils_pour_llm(self):

        outils_llm = []

        for nom in self.outils:

            outil = self.outils[nom]

            outil_llm = {

                "type": "function",

                "function": {

                    "name": nom,

                    "description": outil["description"],

                    "parameters": outil["parameters"]
                }
            }

            outils_llm.append(outil_llm)

        return outils_llm


    # ========================================================
    # EXECUTER UN OUTIL DEMANDER PAR LE LLM
    # ========================================================

    def execution_outil(self, appel):

      nom_outil = appel.function.name
      if nom_outil not in self.outils:
            return f"L'outil {nom_outil}  ne se trouve pas dans le dictionnaire"
      try:
         argument = json.loads(
            appel.function.arguments
        )
      except json.JSONDecodeError:
           return "the transmited argument are invalid"  
      if not isinstance(argument, dict):
          return "Les arguments de l'outil doivent être un objet JSON."
      
      outil = self.outils[nom_outil]
         
      valeur_obligatoire = outil["parameters"]["required"]
      for p in valeur_obligatoire:
            if p not in argument.keys():
                return f" the required parameter {p}  missing "
      parametre = outil["parameters"]["properties"]
      for p in argument.keys():
            if p not in parametre:
                return f"the parameter {p} is not allowed for this tool "
      correspondance = {"string": str ,
                         "integer": int ,
                         "boolean" : bool ,
                         "object" : dict ,
                         "array" : list,}
      for nom_parametre in valeur_obligatoire:
            valeur = argument.get(nom_parametre)

            if valeur is None:
                return f"le parametre {nom_parametre} est obligatoire "
            type_attendu = parametre[nom_parametre]["type"]
            type_python = correspondance[type_attendu]
            if type_attendu == "integer" and type(valeur) is bool:
                return "The value have to be a integer not a boolean"
            if not isinstance(valeur, type_python):
              return (
                f"le parametre {nom_parametre} doit etre du type "
                f"{type_attendu}")
           
      fonction = outil["fonction"]
    
      try: 
        resultat = fonction(**argument)
      except Exception as erreur:
        print(
                f"Erreur dans l'outil '{nom_outil}' : "
                f"{type(erreur).__name__}: {erreur}"
            )  
              
        return "Une erreur est survenue pendant l'exécution de l'outil "
       

      return resultat
     
    # ========================================================
    # BOUCLE PRINCIPALE DE L'AGENT
    # ========================================================

    

    def executer(self):
       nombre_max_iterations = 8
       iteration = 0

       while iteration < nombre_max_iterations:
          iteration += 1

          print(f"Itération de l'agent : {iteration}/{nombre_max_iterations}")

        # 1. On envoie les messages au LLM
          debut = time.perf_counter()

          try:
              response = self.client.chat.completions.create(
                  model=self.modele,
                  messages=self.conversation,
                  tools=self.obtenir_outils_pour_llm()
              )
          except Exception as erreur:
              print(
                  f"Erreur lors de l'appel à OpenRouter : "
                  f"{type(erreur).__name__}: {erreur}"
              )
              raise
          duree = time.perf_counter() - debut
          print(f"Temps de réponse OpenRouter : {duree:.2f} secondes")

         # 2. On récupère le message du LLM
          if response.choices is None or len(response.choices) == 0:
            erreur = getattr(response, "error", None)

            raise RuntimeError(
                f"Le modèle n'a pas fourni de réponse exploitable : {erreur}"
            )

          message = response.choices[0].message

         # 3. Est-ce que le LLM demande un outil ?
          if message.tool_calls:
             message_assistant= {
                 "role": "assistant",
                 "content": message.content,
                 "tool_calls": [
                     {
                     "id":appel.id,
                     "type": "function",
                     "function":{ 
                         "name": appel.function.name,
                         "arguments": appel.function.arguments
                 }
                 }
                 for appel in message.tool_calls
                 
                 ]
             }

            
             self.memoire.enregistrer_message_structure(
                self.conversation_id,
                "assistant",
                message_assistant
               )
            
               # 4. On ajoute la réponse du LLM à l'historique
             self.conversation.append(message_assistant)
 
             # 5. On parcourt les appels d'outils
             for appel in message.tool_calls:
               
               resultat = self.execution_outil(appel)
            
        
                  # 6. On construit la réponse de l'outil
               message_tool = {
                    "role": "tool",
                    "tool_call_id": appel.id,
                    "content": str(resultat)
                }
               self.memoire.enregistrer_message_structure(
                     self.conversation_id,
                     "tool",
                     message_tool )
                # 7. On ajoute le résultat à l'historique
               self.conversation.append(message_tool)
     
          else:
            message_final = {
                "role": "assistant",
                "content": message.content
            }
            # 8. Le LLM n'a plus besoin d'outil
            self.conversation.append(message_final)

            self.memoire.enregistrer_message(
                self.conversation_id,
                "assistant",
                message.content
            )

            return message.content

       # 9. La limite d'itérations a été atteinte
       raise RuntimeError(
         f"L'agent a atteint sa limite de "
         f"{nombre_max_iterations} itérations sans terminer."
            )
    # ========================================================
    # MÉMOIRE
    # ========================================================

    def recevoir(self, message):

      return  self.memoire.ajouter(message , self.nom)


    def lire_memoire(self):

        return self.memoire.afficher(self.nom)


    def chercher(self, mot):

        return self.memoire.rechercher(self.nom , mot)


    def effacer_memoire(self , memoire_id):

        return self.memoire.supprimer_memoire(memoire_id, self.nom)



    def se_souvenir(self, information):

        resultat = self.memoire.rechercher(self.nom , information)

        return len(resultat) > 0
    def fermer_ligne(self):
          self.memoire.fermer()
       
    def charger_conversation(self):
        self.conversation = self.memoire.charger_historique_pour_agent(self.conversation_id, self.utilisateur_id)      
        
        
    

    # ========================================================
    # MÉMOIRE IMPORTANTE
    # ========================================================

    def est_important(self, message):

        mot_important = [
            "client",
            "urgent",
            "important",
            "projet"
        ]

        for mot in mot_important:

           if mot.lower() in message.lower():

                return True

        return False


    def recevoir_et_retenir(self, message):
        print("MESSAGE REÇU PAR PYTHON :", repr(message))
        if self.est_important(message):
         
           return self.recevoir(message)


    # ========================================================
    # CONVERSATION
    # ========================================================

    def discuter(self , message):
        self.memoire.enregistrer_message(
        self.conversation_id,
        "user",
        message
     )

        self.conversation.append( {
            "role" : "user",
            "content" : message }) 


    def afficher_conversation(self):

        return self.conversation


    def effacer_conversation(self):

        self.conversation.clear()


    def finir_conversation(self):

        for message in self.conversation:

            self.recevoir_et_retenir(message)

        self.effacer_conversation()


    # ========================================================
    # ANCIEN SYSTÈME DE DÉTECTION
    # ========================================================







# ============================================================
# LANCEMENT DE L'AGENT
# ============================================================

if __name__ == "__main__":
    modele = "nvidia/nemotron-3-ultra-550b-a55b:free"

    memoire_alice = unbenannt9.Memoire()
    memoire_bob = unbenannt9.Memoire()

    agent1 = Agent("Alice", modele, memoire_alice  , 1, 1)
    agent2 = Agent("Bob", modele, memoire_bob , 1, 2)

    try:
        print( agent1.executer())
        outils = agent1.obtenir_outils_pour_llm()

        for outil in outils:
            print(outil["function"]["name"])

    finally:
        agent1.fermer_ligne()
        agent2.fermer_ligne()