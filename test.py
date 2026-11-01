from unbenannt9 import Memoire

memoire = Memoire()

try:
    conversation_id = memoire.creer_conversation(
        1,
        "Test création automatique"
    )

    print("Nouvelle conversation :", conversation_id)

finally:
    memoire.fermer()