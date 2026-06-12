# 🚀 Lancer l'Application Streamlit

## Option 1: Utiliser le script batch (Windows)

Double-cliquez sur `run_streamlit.bat` ou exécutez dans PowerShell:

```powershell
.\run_streamlit.bat
```

## Option 2: Lancer manuellement

1. **Installer les dépendances:**
```bash
pip install -r requirements_streamlit.txt
```

2. **Lancer l'application:**
```bash
streamlit run streamlit_app.py
```

L'application s'ouvrira automatiquement dans votre navigateur à `http://localhost:8501`

## 📋 Fonctionnalités de l'Interface

### 🔍 Onglet "Analyse"
- **3 modes d'entrée:**
  - 📝 Coller du code directement
  - 📂 Charger un fichier Python
  - 📚 Charger un exemple pré-configuré
- Bouton d'analyse qui lance le processus

### 📊 Onglet "Rapport"
- 📈 Métriques résumées (Total violations, Critical, High, Medium)
- 🎯 Violations détaillées groupées par sévérité
- 🤖 Recommandations IA complètes avec explications
- 📥 Options d'export (JSON et TXT)

### 📚 Onglet "Règles"
- 📖 Référence complète des 14 règles
- 🔍 Filtres par catégorie et sévérité
- 📝 Détails de chaque règle avec patterns

## 🎨 Personnalisation

La couleur des violations:
- 🔴 **Critical** - Rouge
- 🟠 **High** - Orange
- 🟡 **Medium** - Jaune
- 🟢 **Low** - Vert

## 🐛 Dépannage

### L'API Groq ne fonctionne pas
- Vérifiez votre clé API dans le fichier `.env`
- Assurez-vous que la clé est valide et active

### Streamlit ne se lance pas
```bash
pip install --upgrade streamlit langchain langchain-groq
```

### Port 8501 déjà utilisé
```bash
streamlit run streamlit_app.py --server.port 8502
```

## 📊 Exemple de Workflow

1. Ouvrez l'application
2. Collez ou chargez votre code Spark
3. Cliquez sur "🚀 Analyser le Code"
4. Consultez les violations dans l'onglet "Rapport"
5. Lisez les recommandations IA
6. Exportez le rapport en JSON ou TXT
