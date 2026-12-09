# Registre des engagements

## Vision
Une plateforme qui relie les documents d'une PME (devis, commandes, contrats,
bons de livraison, factures, paiements) dans un graphe daté. Elle répond à
« qui a promis quoi, à quel prix, quand, et que s'est-il vraiment passé ? »,
et montre la preuve de chaque conclusion : document, page, ligne.

Porte d'entrée : contrôler une facture fournisseur avant paiement, par rapport
au devis, à la commande et au bon de livraison.
Cible supposée : petites entreprises de l'artisanat et du bâtiment en Allemagne,
peut-être via les cabinets comptables. SaaS en ligne, sans présence sur place.
La demande reste à valider avec de vrais clients.

## Double objectif
1. Apprendre assez pour choisir et défendre chaque technologie, et savoir
   travailler en équipe (pull requests, revue de code, tests, CI, Docker,
   tickets). Voir « Compétences d'équipe » dans `JOURNAL.md`.
2. Aboutir à un produit commercialisable, assez solide pour être vendu :
   c'est la priorité, pour ne pas dépendre d'un employeur.

## Méthode pédagogique (à respecter à chaque session)
- Répondre en français, avec des mots simples.
- Lire `JOURNAL.md` au début d'une session ; le mettre à jour à la fin.
- L'utilisateur tape le code lui-même. Ne pas modifier le code à sa place sans demande explicite.
- Pour chaque étape : il propose une solution, on la relit, on donne une piste avant
  la solution, puis il réexplique avec ses mots.
- Expliquer chaque commande et chaque nouvelle ligne de code.
- Une seule leçon à la fois. Introduire une technologie quand le produit en a besoin.
- Aller à l'essentiel : peu de questions écrites, surtout pour les étapes
  mécaniques. Après un essai, donner la correction et faire pratiquer.
  Garder les longues réflexions pour les notions importantes.
- Relier les problèmes aux mathématiques appliquées quand c'est utile
  (affectation, appariement probabiliste, statistiques robustes, évaluation).
- Terminal : Ubuntu 24.04 (WSL), dossier `~/ia_Agent`.

## Règles techniques
- L'IA extrait et explique ; Python et SQL calculent les montants et les écarts.
- Toute conclusion porte sa preuve (document, version, page, ligne).
- Aucun montant en `float` : `Decimal` en Python, `numeric` en PostgreSQL.
- Chaque donnée appartient à une entreprise ; l'accès est vérifié côté serveur et dans la base.
- Identifier par id, jamais par nom.
- Documents : empreinte du contenu et versions, car un nom de fichier ne suffit pas.
- Jamais de secret dans le code, Git, les journaux ou le chat. Ne pas lire `.env`
  ni `Dongmo-key.txt`.
- Données de test : fictives ou anonymisées.

## Structure actuelle
- `main.py` : routes FastAPI
- `service_conversation.py` : lancement d'une conversation
- `agent.py` : classe `Agent` (boucle LLM et outils)
- `memoire.py` : classe `Memoire` (requêtes SQL)
- `database/connexion.py` : connexion PostgreSQL (port lu depuis `POSTGRES_PORT`)
- `Dockerfile`, `compose.yaml` : API et PostgreSQL dans Docker
  (API sur `127.0.0.1:8001`, base sur `127.0.0.1:5433`)
