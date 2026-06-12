# 🚀 LANCEMENT RAPIDE - SPARK OPTIMIZER

## ⚡ 3 Façons de Lancer l'App Web

### 🎯 **MÉTHODE 1: Ligne de Commande (Recommandée)**

```bash
cd /Users/nathan_jobs/Documents/SparkOptimizor
source venv/bin/activate  # macOS/Linux
pip install -r requirements_streamlit.txt
streamlit run streamlit_app.py
```

✅ **Résultat:**
- ✓ Dépendances installées
- ✓ App lancée automatiquement
- ✓ Navigateur ouvert à http://localhost:8501

---

### 🎯 **MÉTHODE 2: Script Windows PowerShell**

```powershell
.\scripts\launch_web.ps1
```

✅ **Résultat:**
- ✓ Activation venv automatique
- ✓ Installation dépendances
- ✓ Navigateur ouvert automatiquement

---

### 🎯 **MÉTHODE 3: Script Windows Batch**

```cmd
.\scripts\launch_web.bat
```

✅ **Résultat:**
- ✓ Double-clic pour lancer
- ✓ Tout automatique
- ✓ Accès à http://localhost:8501

---

## 🌐 Après le Lancement

### ✅ Votre navigateur s'ouvre automatiquement

L'app Streamlit s'affiche avec 3 onglets :

1. **🔍 Analyse** - Importez votre code Spark (3 modes)
2. **📊 Rapport** - Visualisez violations et recommandations IA
3. **📚 Règles** - Consultez les 15 règles d'optimisation

---

## 📝 Premiers Pas

### Étape 1: Préparez votre Code Spark

```python
# Exemple de code à analyser
df = spark.read.csv("data.csv")
df = df.filter("age > 18")
df.write.parquet("output")
```

### Étape 2: Importez le Code

- **Copier-coller** dans l'onglet Analyse
- **OU téléverser** un fichier `.py`
- **OU utiliser** un exemple pré-configuré

### Étape 3: Visualisez le Rapport

- **Métriques** : Nombre total de violations
- **Violations** : Détails par sévérité (Critical/High/Medium/Low)
- **Recommandations IA** : Solutions d'optimisation

### Étape 4: Exportez les Résultats

- **JSON** : Pour intégration API
- **TXT** : Pour partage simple

---

## 🔧 Configuration Minimale

Assurez-vous de modifier `llm.py` avec votre clé Groq :

```python
# llm.py ligne 13
XAI_API_KEY = "gsk_VotreClé..."  # ← À remplacer
```

---

## 🐛 Problèmes Courants

| Problème | Solution |
|----------|----------|
| Port 8501 en usage | `streamlit run streamlit_app.py --server.port 8502` |
| GROQ_API_KEY manquante | Ajouter votre clé dans `llm.py` |
| Imports manquants | `pip install -r requirements_streamlit.txt` |
| Venv pas activé | `source venv/bin/activate` |

---

## ✨ Prochaines Étapes

- Consultez [EXAMPLES.md](EXAMPLES.md) pour des exemples détaillés
- Lisez [PARSER_GUIDE.md](PARSER_GUIDE.md) pour la doc technique
- Explorez [STREAMLIT_GUIDE.md](STREAMLIT_GUIDE.md) pour l'interface web
