from dotenv import load_dotenv
import os

load_dotenv()

import json
import psycopg 
import os
class Memoire:
    def __init__(self, connexion): # Ne cree plus lui-même sa propre connexion
      self.connexion = connexion
      self.curseur = connexion.cursor()
      

    def rechercher (self , nom, mot):
       requete = """ select m.contenu from agents as a join memoires as m on a.id = m.agent_id  where a.nom = %s and m.contenu ilike %s; """
       
       self.curseur.execute(requete , (nom , "%" + mot +"%")) 
        
       resultat = self.curseur.fetchall()
       return resultat
    def charger_historique(self , conversation_id , utilisateur_id):
        requete = """
        SELECT m.role, m.contenu
        FROM messages AS m
        JOIN conversations AS c
            ON c.id = m.conversation_id
        WHERE m.conversation_id = %s
        AND c.utilisateur_id = %s
        ORDER BY m.id;
    """
        self.curseur.execute(requete , (conversation_id, utilisateur_id))
        resultat = self.curseur.fetchall()
        return resultat
    
    def charger_historique_pour_agent(self , conversation_id , utilisateur_id):
        resultat = self.charger_historique(conversation_id , utilisateur_id)
        historique = []
        for role , contenu in resultat:
             donnees = None
             if role in ("assistant", "tool"):
              try:
                donnees = json.loads(contenu)
              except (json.JSONDecodeError, TypeError):
                donnees = None

             if (
                isinstance(donnees, dict)
                and donnees.get("_format") == "agent_tool_message_v1"
                and isinstance(donnees.get("message"), dict)
            ):
                historique.append(donnees["message"])
                continue
             historique.append({
                 "role": role,
                 "content": contenu
             })
        return historique

    def fermer(self):
       self.curseur.close()
      
       return "La connexion est bien fermer" 
    def recherche_id(self , nom):
       requete = """ select a.id from agents as a where a.nom  ilike %s;  """ 
       self.curseur.execute(requete , (nom,) )
       resultat = self.curseur.fetchone()
       if resultat is None:
           return None
       return resultat[0]
    def ajouter(self , contenu ,nom):
        identifiant = self.recherche_id(nom)
        if identifiant is None: 
           return False
        agent_id = identifiant
        requete =  """ insert into memoires (agent_id , contenu ) values ( %s,  %s) returning id , agent_id , contenu;  """
        
        self.curseur.execute( requete , (agent_id , contenu))
        memoire_id = self.curseur.fetchone()
        self.connexion.commit()
        return memoire_id
    def afficher(self , nom ): 
        requete = """ select m.contenu from memoires as m join agents as a on a.id = m.agent_id where a.nom ilike %s; """
        self.curseur.execute( requete , ( f"%{nom}%", ) ) 
        resultat = self.curseur.fetchall()
        return resultat
        
    def rechercher_memoire_par_id(self , memoire_id):
        requete = """ select id , agent_id , contenu from memoires where id = %s; """
        self.curseur.execute(requete , (memoire_id,))
        resultat = self.curseur.fetchone() 
        return resultat
    def modifier_memoire(self , contenu , memoire_id ): 
        requete = """ update memoires set  contenu = %s where id = %s; """
        self.curseur.execute(requete , (  contenu , memoire_id )) 
        if self.curseur.rowcount == 1:
              self.connexion.commit() 
              return True
        else:
            return False
    def supprimer_memoire(self , memoire_id, nom):
        requete = """
        DELETE FROM memoires AS m
        USING agents AS a
        WHERE m.agent_id = a.id
          AND m.id = %s
          AND a.nom = %s;
    """
        self.curseur.execute(requete , (memoire_id, nom))
        if self.curseur.rowcount ==1:
            self.connexion.commit()
            return True
        return False
    
    def enregistrer_message(self, conversation_id, role, contenu):
     requete = """
        INSERT INTO messages (conversation_id, role, contenu)
        VALUES (%s, %s, %s)
        RETURNING id;
      """

     self.curseur.execute(
        requete,
        (conversation_id, role, contenu)
     )

     resultat = self.curseur.fetchone()
     self.connexion.commit()

     return resultat[0]    
    def enregistrer_message_structure(self,conversation_id,    role,
            message):

      donnees = {
        "_format": "agent_tool_message_v1",
        "message": message
        }

      contenu_json = json.dumps(
        donnees,
        ensure_ascii=False
        )

      return self.enregistrer_message(
        conversation_id,
        role,
        contenu_json
         )
    def creer_conversation(self, utilisateur_id, titre):
      requete = """
        INSERT INTO conversations (utilisateur_id, titre)
        VALUES (%s, %s)
        RETURNING id;
       """

      self.curseur.execute(
        requete,
        (utilisateur_id, titre)
    )

      resultat = self.curseur.fetchone()

      self.connexion.commit()
      return resultat[0]
    def conversation_existe(self, conversation_id ,utilisateur_id ):
     requete = """
        SELECT EXISTS (
            SELECT 1
            FROM conversations
            WHERE id = %s
            AND utilisateur_id = %s
        );
      """

     self.curseur.execute(requete, (conversation_id, utilisateur_id ))
     resultat = self.curseur.fetchone()
     return resultat[0]
    def lister_conversations(self, utilisateur_id):
     requete = """
        SELECT id, titre, cree_le
        FROM conversations
        WHERE utilisateur_id = %s
        ORDER BY cree_le DESC;
      """

     self.curseur.execute(requete, (utilisateur_id,))
     resultat = self.curseur.fetchall()

     return resultat
    def obtenir_nom_utilisateur(self , utilisateur_id):
       requete = """select nom from utilisateurs where utilisateurs.id = %s"""
       self.curseur.execute(requete , (utilisateur_id,))
       resultat = self.curseur.fetchone()
      
       if resultat is None:       
        raise ValueError(  f"L'utilisateur ayant l'identifiant {utilisateur_id} n'existe pas ")
       return resultat[0] 
         
     
if __name__== "__main__"  :
    #print(memoire.rechercher("SQL"))
     memoire = Memoire()
     try:
         
         resultat = memoire.obtenir_nom_utilisateur(1)
         #resultat = memoire.rechercher("Bob" , "docker")
         print(resultat)
     finally:
             
        memoire.fermer()
