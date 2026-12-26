Agent SQL - Groupe 10
Islam Hjiouij Sahli (SMI0041/24)
Zakaria Oulad Ben Brahim (SMI0031/24)

Notre projet permet de poser des questions en français sur une base SQLite
contenant des données fictives de cybersécurité.

Installation (Python 3.9+)
1. Télécharger le dépôt et ouvrir un terminal dans le dossier.
2. python -m venv venv
3. Windows cmd : venv\Scripts\activate
   PowerShell : .\venv\Scripts\Activate.ps1
   Linux : source venv/bin/activate
4. python -m pip install -r requirements.txt
5. La base cyber.db est fournie. Pour la recréer : python create_db.py
   Attention, cette commande remplace les données de démonstration.

Financement et accès à l'API
Dans le cadre de ce projet, notre groupe utilise sa propre clé API OpenAI
et ses crédits personnels. La clé secrète n'est pas incluse dans le dépôt.
Pour l'évaluation, le professeur peut utiliser sa propre clé API ou demander
au groupe un accès temporaire dédié, transmis par un canal privé.

Exécution complète sous Windows PowerShell
Ouvrir PowerShell dans le dossier contenant agent.py, puis exécuter :

python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:OPENAI_API_KEY="VOTRE_CLE_API_COMPLETE"
$env:OPENAI_MODEL="gpt-4.1-mini"
python agent.py

Remplacer VOTRE_CLE_API_COMPLETE par une clé valide, sans la publier.
La politique d'exécution et les variables ci-dessus sont limitées à la session
PowerShell. Il faut reconfigurer les variables dans une nouvelle session.
Taper quit pour quitter l'agent.
En cas d'erreur NotFoundError (404), vérifier l'accès au modèle et la configuration API.
Pour tester sans API : python agent.py --local

Mode LLM (connexion Internet et clé API OpenAI nécessaires)
Windows cmd : set OPENAI_API_KEY=VOTRE_CLE
PowerShell : $env:OPENAI_API_KEY="VOTRE_CLE"
Linux : export OPENAI_API_KEY=VOTRE_CLE
python agent.py
Le modèle par défaut est gpt-4.1-mini, configurable via OPENAI_MODEL.
Ne jamais publier la clé sur GitHub. L'API peut être payante.
Les questions, le schéma et les résultats des outils sont envoyés à l'API.
Utiliser uniquement les données fictives fournies pour cette démonstration.

Mode local sans clé : python agent.py --local
Ce mode utilise les règles de la première version et comprend moins de questions.

Exemples à essayer :
- Combien d'incidents critiques non résolus ?
- Quel type d'incident est le plus fréquent ?
- Combien d'incidents en décembre 2026 ? (mode LLM)
- sql: DROP TABLE incidents (doit être refusé)

Tests : python -m pytest
Les tests simulés ne nécessitent pas de clé API.
Le mode LLM réel doit être essayé avec une clé valide avant la soutenance.
