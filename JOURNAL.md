# Journal

## Où on en est
- Palier 0 : fondations. Branche `chore/assainissement`.
- Leçons 1 à 4 terminées. Prochaine : 5 (corriger deux bugs en TDD).

## Paliers
0. Fondations : Git propre, noms clairs, pytest, Docker, CI
1. Contrôle de facture : PDF/XML, OCR, SQL, `Decimal`, affectation des lignes
2. Multi-entreprise : Supabase, Auth, RLS, stockage, déploiement
3. Le graphe : modèle de données, appariement d'entités, versions, tâches
4. Questions et preuves : RAG, pgvector, recherche hybride, évaluation, MCP
5. Surveillance : séries de prix, anomalies, doublons, renouvellements
6. Échelle et vente : 1 million de documents, observabilité, paiement, RGPD

## Palier 0 : fondations
- [x] Leçon 1 : Git essentiel (3 zones, 10 commandes), compléter `.gitignore`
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
  - Commit du journal `27566a6` : préfixe faux (`refactor:` au lieu de `docs:`)
    et espace manquant ; déjà poussé, donc laissé tel quel
  - Branche poussée avec `git push -u` (SSH) ; pull request en brouillon
    ouverte vers `recuperation` ; description à détailler
  - Description de la pull request : 2 versions écrites par l'utilisateur,
    revues ; version finale publiée sur GitHub (2026-12-05)
  - À retravailler : décrire précisément (objectif, problèmes connus),
    ne pas oublier de commit dans « Fait », relire l'orthographe
  - A compris le changement du code : la connexion vient de
    `database/connexion.py` et est passée à `Memoire` (injection de dépendance)
  - Notion vue : commit ≠ push ≠ fusion ; du code inachevé peut vivre sur une
    branche et dans une pull request en brouillon, jamais dans la branche principale
  - En cours : corriger le message docs, puis commit du code (préfixe à proposer)
  - Notions vues : lire `xxd`, `cat -A`, `git check-ignore -v`, LF et CRLF
- [x] Leçon 2 : renommer les modules, retirer les fichiers inutiles
  - Noms proposés par l'utilisateur : `agent.py` et `memoire.py` (sans accent)
  - Fait : `git mv` des deux fichiers ; vu `ModuleNotFoundError` en direct
  - Erreurs de raisonnement corrigées : `grep "Agent"` trouvait aussi
    `MessageAgent` (utiliser `grep -w`) ; « importé » ne veut pas dire
    « utilisé », ni « qui fonctionne »
  - Fait : imports corrigés, blocs `__main__` cassés et `test.py` supprimés ;
    vérifié (`grep` vide, `import main` sans erreur, diff relu)
  - Commits `c73d6ec` (renommage) et `f9c0cc9` (docs), poussés
  - Erreur répétée 2 fois : `refactor:` utilisé pour des fichiers `.md`
    (doit être `docs:`, en minuscule, verbe à l'infinitif) ; à vérifier au
    prochain commit de documentation
  - Fichiers inutiles supprimés avec `git rm`, message corrigé avec
    `--amend`, poussé : `8c40380`
- [x] Leçon 3 : dépendances, configuration et démarrage Docker
  - Constats : Docker Engine installé dans Ubuntu (`docker.io`), mais pas
    Docker Compose ; `requirements.txt` en UTF-16 avec CRLF (créé sous
    Windows) et sans `openai` ni `python-dotenv` ; clé OpenRouter non transmise
    au conteneur ; port `5433` écrit en dur ; tables seulement dans l'ancien
    volume `ia_agent_postgres_data`
  - Méthode : lancer, lire l'erreur, corriger, relancer
  - Fait : `docker-compose-v2` installé, `requirements.txt` régénéré
    (non commité) ; l'image se construit
  - A prédit seul le `KeyError: 'OPENROUTER_API_KEY'` ✅
  - Notions vues : lire une trace d'erreur de bas en haut ; secrets transmis au
    lancement (`environment` + `${...}`), jamais copiés dans l'image
  - Clé ajoutée dans `compose.yaml` : l'API démarre (`Up`) ✅
  - A prédit seul l'erreur du port `5433` ✅ (`Internal Server Error`)
  - Notion vue : port de l'hôte (5433) et port du conteneur (5432) ;
    entre conteneurs, on utilise le nom du service (`db`) et le port interne
  - Écrit seul : `port=int(os.environ.get("POSTGRES_PORT", "5432"))` ✅
  - `GET /memoire/1` renvoie 200 depuis Docker : le projet démarre 🎉
  - Expliqué en détail : conteneur ≠ machine virtuelle, réseau Docker, DNS par
    nom de service, publication de ports, `127.0.0.1` contre `0.0.0.0`,
    PostgreSQL ne parle pas HTTP
  - Commits `5634679` (`build:`) et `16bb679` (`fix:`, corrigé avec
    `--amend`), poussés
  - Dockerfile réordonné : reconstruction en 1,3 s au lieu de 44 s (`CACHED`)
  - API limitée à `127.0.0.1:8001` (vérifié avec `docker compose ps`)
  - 2 commits faits mais messages fautifs (fautes, nom au lieu de verbe,
    « ajout du cache » inexact) ; non poussés : refaire avec
    `git reset --soft HEAD~2` (notion nouvelle)
  - Refaits avec `git reset --soft HEAD~2` : `43f523c`, `05f80a8`, poussés
  - Commit docs `953ebd2` : `doc:` sans espace au lieu de `docs: ` (poussé)
- [x] Leçon 4 : premiers tests avec pytest
  - Plan : pytest dans `requirements-dev.txt` (pas dans l'image), tester
    `Agent.execution_outil` avec une fausse mémoire (injection de dépendance),
    lancer avec `python -m pytest`
  - Fait : pytest installé, `requirements-dev.txt`, `tests/conftest.py`,
    premier test qui passe (`1 passed`)
  - Bloqué pour écrire seul les tests suivants : guidage en 3 niveaux
    (un test expliqué, un test à trous, un test seul) + recette en 3 questions
  - Erreurs corrigées : `{p}` copié depuis `agent.py` (variable inconnue dans
    le test) ; nom sans `test_` (ignoré par pytest) ; résultat attendu deviné
    au lieu de suivre le chemin du code
  - 4 tests écrits ; vu un test échouer volontairement et lu le diff de pytest
  - Incident : `>` au lieu de `>>` a écrasé `.gitignore` (secrets plus ignorés) ;
    détecté avant push ; réparé avec `git restore --source=HEAD~1`, puis
    `git add` + `git commit --amend --no-edit`
  - Leçons : relire `git diff --staged` et le résumé (`deletions`) avant de
    commiter ; `--amend` ne prend que ce qui est préparé ; pytest ignore
    lui-même `.pytest_cache/`
  - Commit `042e636` : `test: ajouter les premiers tests de l'agent` (3 fichiers)
  - Reste dans la leçon 3 : limiter le port de l'API à `127.0.0.1`, ordre des
    couches du Dockerfile (cache)
  - Dockerfile, 1er essai : 2 `COPY` mais `RUN pip install` encore après
    `COPY . .` ; corrigé (installer entre les deux `COPY`)
  - Idée pour la leçon 6 : vérifier automatiquement le format des messages
    de commit dans la CI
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
