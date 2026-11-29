#Agent IA
from database.connexion import creer_connexion
from service_conversation import ServiceConversation
from unbenannt7 import Agent
from fastapi import FastAPI ,HTTPException , Depends
from pydantic import BaseModel
from   unbenannt9 import Memoire
import os
def fournir_memoire():
    connexion = creer_connexion()
    memoire = Memoire(connexion)
    try:
        yield memoire # yiel permet de donner la memoire á l'endpoint et mettre la fonction sur pause
    finally: 
        memoire.fermer()
        connexion.close()

app = FastAPI()
class Message(BaseModel):
    message: str
    nom: str
    

@app.post("/message")
def recevoir_message( message: Message):
    
    return {"message": message.message , "nom" : message.nom}

class MemoireResponse(BaseModel):
    id : int 
    agent_id : int 
    contenu: str 

@app.get("/memoire/{memoire_id}" , response_model = MemoireResponse) 
def obtenir_memoire( memoire_id : int , memoire : Memoire = Depends( fournir_memoire) ):
    resultat = memoire.rechercher_memoire_par_id(memoire_id)
    if resultat is None:
        raise HTTPException( status_code = 404 , detail = "Memoire introuvable") 
    return { "id" : resultat[0] , "agent_id" : resultat[1]  , "contenu": resultat[2] } 

class Message1(BaseModel):
    contenu : str 
    nom : str
@app.post("/message/" , status_code = 201 , response_model = MemoireResponse)

def ajouter_contenu( message : Message1 , memoire : Memoire = Depends(fournir_memoire) ):
    
     resultat = memoire.ajouter( message.contenu , message.nom ) 
     if resultat is False:
         raise HTTPException( status_code = 404 , detail = "Cet agent n'existe pas")
     return { "id" : resultat[0] , "agent_id" : resultat[1]  , "contenu": resultat[2] }     
class modificationmemoire(BaseModel):
    contenu: str
         
@app.put("/memoires/{memoire_id}")   
def modifier_memoire(memoire_id: int ,modifier: modificationmemoire, memoire: Memoire = Depends(fournir_memoire) ) :
  resultat =   memoire.modifier_memoire(modifier.contenu, memoire_id) 
  
  if resultat is False:
      raise HTTPException( status_code = 404 , detail=  "Mémoire introuvable")
  return {"message" : "Memoire modifié avec succès"}

@app.delete("/memoires/{memoire_id}")
def supprimer__la_memoire(memoire_id : int, nom:str , memoire : Memoire = Depends(fournir_memoire) ):
    resultat =  memoire.supprimer_memoire(memoire_id ,nom)
    if  resultat is False:
        raise HTTPException( status_code = 404 , detail = "Mémoire introuvable")
    return {"message": " mémoire suprimé avec succès"}   
class MessageAgent(BaseModel):
    utilisateur_id: int
    message : str
    conversation_id : int | None = None
@app.post("/agent/message")
def envoyer_message(
    donnees: MessageAgent,
    memoire: Memoire = Depends(fournir_memoire)
):

    service = ServiceConversation(memoire)

    modele = "nvidia/nemotron-3-ultra-550b-a55b:free"
    try: 
      resultat = service.envoyer_message(
        
        modele=modele,
        utilisateur_id=donnees.utilisateur_id,
        conversation_id=donnees.conversation_id,
        message=donnees.message
    )
    except ValueError as erreur:
        raise HTTPException(status_code=404 ,
                            detail= str(erreur) )

    return resultat 
    
        
### Creation des Agents


#Fonctionnalités de test 
#Nouvelles fonctionnalite
#test_reset
#Modification pour tester Github
# Modification faite directement sur Github
# Modification depuis ordinateur A
