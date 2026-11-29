# Journal

## Où on en est
- Palier 0 : fondations. Branche `chore/assainissement`.
- Leçon en cours : 1 (Git et `.gitignore`).

## Paliers
0. Fondations : Git propre, noms clairs, pytest, Docker, CI
1. Contrôle de facture : PDF/XML, OCR, SQL, `Decimal`, affectation des lignes
2. Multi-entreprise : Supabase, Auth, RLS, stockage, déploiement
3. Le graphe : modèle de données, appariement d'entités, versions, tâches
4. Questions et preuves : RAG, pgvector, recherche hybride, évaluation, MCP
5. Surveillance : séries de prix, anomalies, doublons, renouvellements
6. Échelle et vente : 1 million de documents, observabilité, paiement, RGPD

## Palier 0 : fondations
- [ ] Leçon 1 : Git essentiel (3 zones, 10 commandes), compléter `.gitignore`
  et `.dockerignore`, premier commit propre
  - Q1 : a trouvé que le dump de la base ne doit pas partir sur GitHub
  - Q2 : a trouvé `backups/` (bon)
  - Q3 : a vu `..env` mais pas lu l'hexadécimal ; expliqué : `.gitignore` finit
    sans `0a`, donc `>>` aurait créé `.envbackups/`
  - Q4 : pensait que `.gitignore` agit aussi sur les fichiers suivis ; corrigé
    (seulement les non suivis ; sinon `git rm --cached`)
  - A bien expliqué pourquoi ajouter le retour à la ligne avant `>>`
  - A corrigé `backup/` en `backups/`, retiré les lignes vides, converti CRLF
    en LF : `.gitignore` est propre (vérifié avec `cat -A` et `check-ignore`)
  - Confusion corrigée : le `/` final veut dire « dossier seulement », ce n'est
    pas un séparateur de lignes ; ne jamais en mettre après `.env` ou un fichier
  - `.dockerignore` exclut maintenant `backups/` (vérifié avec `cat -A`) ;
    a bien expliqué pourquoi `.env/` serait une erreur
  - Premier commit propre fait : `c472c0b` (`.gitignore` et `.dockerignore`)
  - Commit docs fait puis corrigé avec `--amend` : `e9e4952`
    (a vu que l'identifiant change : d'où la règle « jamais après push »)
  - Commit de code fait : `2e821c0` (`refactor:`, titre court + corps)
  - Notion vue : titre de moins de 72 caractères, verbe à l'infinitif,
    détails dans le corps (second `-m`)
  - En cours : commit du journal, `git push -u`, pull request en brouillon
  - A compris le changement du code : la connexion vient de
    `database/connexion.py` et est passée à `Memoire` (injection de dépendance)
  - Notion vue : commit ≠ push ≠ fusion ; du code inachevé peut vivre sur une
    branche et dans une pull request en brouillon, jamais dans la branche principale
  - En cours : corriger le message docs, puis commit du code (préfixe à proposer)
  - Notions vues : lire `xxd`, `cat -A`, `git check-ignore -v`, LF et CRLF
- [ ] Leçon 2 : renommer les modules, retirer les fichiers inutiles
- [ ] Leçon 3 : dépendances, configuration et démarrage Docker
- [ ] Leçon 4 : premiers tests avec pytest
- [ ] Leçon 5 : corriger transactions et historique de l'agent
- [ ] Leçon 6 : GitHub Actions

L'authentification et la séparation des entreprises arrivent au palier 2.
Ne pas exposer l'API sur Internet avant.

## Compétences d'équipe (fil rouge de tous les paliers)
But : pouvoir travailler dans une équipe de développement, en plus de vendre
le produit. On les pratique dans le projet, pas à part.
- Pull requests et revue de code : à partir du palier 0, chaque branche
  passe par une pull request sur GitHub, relue avant fusion.
- Tickets : chaque tâche devient une *issue* GitHub, reliée à sa pull request.
- Tests et CI : déjà au palier 0 (pytest, GitHub Actions) ; pas de fusion
  si les tests échouent.
- Docker : déjà au palier 0.
- Lire le code des autres : à chaque palier, lire et expliquer une
  bibliothèque utilisée (par exemple FastAPI, psycopg).
- Coder sans IA : à chaque palier, un petit exercice fait seul, sans aide.
- Préparer l'embauche : README clair, projet présentable, entraînement aux
  questions d'entretien et aux algorithmes de base (fin des paliers 3 et 6).

## Décisions
- 2026-11-22 : première porte d'entrée = contrôle des factures fournisseurs.
- 2026-11-25 : vision validée = registre des engagements.
- 2026-11-25 : dossier de travail = `~/ia_Agent` dans Ubuntu. La copie du Bureau
  n'est plus utilisée.
- Les clés seront remplacées plus tard (choix de l'utilisateur).
- 2026-11-28 : objectif confirmé : un produit **commercialisable**, pour ne pas
  dépendre d'un employeur. La formation inclut aussi les compétences d'équipe
  (voir la section dédiée), pour être employable et réutiliser tout ça dans de
  futurs projets.

## Leçons terminées
Aucune pour l'instant.
