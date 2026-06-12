# ⚡ Spark Optimizer

**AI-Powered Spark Code Analysis & Recommendations**

Un outil intelligent pour analyser du code Spark (PySpark), détecter les problèmes de performance et recevoir des recommandations alimentées par l'IA pour optimiser votre code.

---

## 🌟 Caractéristiques

- **🔍 Analyse de code Spark** : Détecte 15+ violations de règles d'optimisation
- **🤖 Recommandations IA** : Utilise Claude/Groq pour fournir des explications détaillées
- **📊 Interface web** : Streamlit pour une expérience utilisateur fluide
- **⚡ 3 modes d'entrée** : Copier-coller, fichier Python, ou exemples pré-configurés
- **📈 Rapport complet** : Métriques, violations détaillées, recommandations AI
- **📥 Export** : JSON et TXT pour partager les résultats

---

## 📁 Structure du Projet

```
SparkOptimizor/
├── src/                           # Code source principal
│   ├── __init__.py               # Package principal
│   ├── analyzer.py               # Détection des violations
│   ├── parser.py                 # Analyse AST du code Spark
│   ├── llm.py                    # Intégration Groq/Claude
│   └── ui/                       # Interface utilisateur
│       ├── __init__.py
│       └── streamlit_app.py      # Application Streamlit
│
├── config/                        # Configuration
│   ├── __init__.py               # Settings et paramètres
│   └── .streamlit/               # Config Streamlit
│       └── config.toml           # Paramètres Streamlit
│
├── rules/                         # Règles d'analyse
│   └── spark_rules.json          # 15 règles d'optimisation
│
├── tests/                         # Tests unitaires
│   ├── __init__.py
│   ├── test_analyzer.py
│   ├── test_parser.py
│   └── test_llm.py
│
├── docs/                          # Documentation
│   ├── QUICK_START.md            # Guide de démarrage rapide
│   ├── EXAMPLES.md               # Exemples d'utilisation
│   ├── PARSER_GUIDE.md           # Documentation du parser
│   └── STREAMLIT_GUIDE.md        # Guide Streamlit
│
├── scripts/                       # Scripts utilitaires
│   ├── launch_web.bat            # Lancement Windows
│   ├── launch_web.ps1            # PowerShell Windows
│   └── run_streamlit.ps1         # Streamlit Windows
│
├── .streamlit/                    # Configuration Streamlit
│   └── config.toml               # Paramètres d'exécution
│
├── requirements_streamlit.txt    # Dépendances Python
├── main.py                        # Point d'entrée CLI
├── streamlit_app.py              # Point d'entrée Streamlit
├── README.md                      # Ce fichier
└── venv/                          # Environnement virtuel
```

---

## 🚀 Installation Rapide

### Prérequis
- **Python 3.8+**
- **pip** ou **conda**
- **Clé API Groq** (gratuite sur [groq.com](https://groq.com))

### 1️⃣ Cloner le projet

```bash
cd /Users/nathan_jobs/Documents/SparkOptimizor
```

### 2️⃣ Créer un environnement virtuel

```bash
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# ou
venv\Scripts\activate     # Windows
```

### 3️⃣ Installer les dépendances

```bash
pip install -r requirements_streamlit.txt
```

### 4️⃣ Lancer l'application

```bash
streamlit run streamlit_app.py
```

L'application s'ouvrira automatiquement à `http://localhost:8501`

---

## 📖 Utilisation

### Mode 1: Copier-Coller du Code

1. Sélectionnez l'onglet **"🔍 Analyse"**
2. Choisissez **"📝 Coller du code"**
3. Collez votre code Spark
4. Cliquez sur **"Analyser le code"**

### Mode 2: Charger un Fichier Python

1. Sélectionnez **"📂 Charger un fichier"**
2. Téléversez votre fichier `.py`
3. Le rapport s'affiche automatiquement

### Mode 3: Utiliser des Exemples

1. Sélectionnez **"📚 Exemple"**
2. Choisissez un exemple pré-configuré
3. Analysez immédiatement

### Visualiser les Résultats

L'onglet **"📊 Rapport"** affiche :

- **Métriques résumées** : Total violations, Critical, High, Medium
- **Violations détaillées** : Groupées par gravité
- **Recommandations IA** : Explications et suggestions d'optimisation
- **Export** : Téléchargez en JSON ou TXT

### Consulter les Règles

L'onglet **"📚 Règles"** référence les 15 règles avec :

- Descriptions détaillées
- Filtres par catégorie
- Exemples et patterns

---

## 📋 Règles d'Analyse (15 Règles)

| ID | Nom | Sévérité | Catégorie |
|:---:|---|:---:|---|
| 1 | Unnecessary Shuffling | High | Performance |
| 2 | Python UDF Usage | High | Performance |
| 3 | Excessive Caching | Medium | Memory |
| 4 | Data Skew Issues | Critical | Performance |
| 5 | Unnecessary Loops | High | Code Quality |
| 6 | Repartition Usage | Medium | Performance |
| 7 | Missing Partitioning | High | Performance |
| 8 | Broadcast Optimization | Medium | Memory |
| 9 | Spill Risk | Critical | Memory |
| 10 | File Format Choice | Low | Storage |
| 11 | Window Function Optimization | Medium | Performance |
| 12 | Action Duplication | High | Code Quality |
| 13 | Null Handling | Medium | Data Quality |
| 14 | Filter Ordering | Medium | Performance |
| 15 | Join Strategy | High | Performance |

---

## 🛠️ Modules Principaux

### `src/analyzer.py`

Détection des violations basée sur les règles :

```python
from src.analyzer import RuleEngine, ViolationDetector

rule_engine = RuleEngine("rules/spark_rules.json")
detector = ViolationDetector(rule_engine)
violations = detector.analyze(parser_output)
```

### `src/parser.py`

Analyse AST du code Spark :

```python
from src.parser import CodeParserEngine

parser = CodeParserEngine()
result = parser.parse("df.read.csv('file.csv')")
```

### `src/llm.py`

Intégration avec Claude/Groq :

```python
from src.llm import SparkCodeAnalyzer

analyzer = SparkCodeAnalyzer()
report = analyzer.analyze_and_report(code)
```

### `src/ui/streamlit_app.py`

Interface web interactive avec Streamlit.

---

## 📊 Exemple de Rapport

### Entrée
```python
df = spark.read.csv("data.csv")
df = df.filter("age > 18")
df = df.groupBy("city").count()
df.show()
```

### Violations Détectées
```
🔴 CRITICAL: Data Skew Risk
   - groupBy sans partitioning préalable
   - Risque de déséquilibre de données

🟠 HIGH: Missing Optimization
   - filter() doit être appliqué avant groupBy()
   - Économiserait 40% du shuffle
```

### Recommandations AI
```
💡 Optimisation Suggérée:

df = spark.read.csv("data.csv")
df = df.filter("age > 18")  # Filtrer LE PLUS TOT POSSIBLE
df = df.repartition(10, "city")  # Pré-partition
df = df.groupBy("city").count()
df.show()

Impact: -40% shuffle, +35% vitesse
```

---

## 🔐 Configuration API Keys

### Groq API Key

1. Créez un compte sur [console.groq.com](https://console.groq.com)
2. Générez une clé API
3. Ajoutez à votre `.env` :

```bash
export GROQ_API_KEY="votre_clé_ici"
```

ou dans `llm.py`:

```python
XAI_API_KEY = "gsk_..."  # Remplacez avec votre clé
```

---

## ⚙️ Configuration (config/)

### `config/__init__.py`

Paramètres centralisés :

```python
# Chemins
PROJECT_ROOT = Path(__file__).parent.parent.parent
RULES_FILE = PROJECT_ROOT / "rules" / "spark_rules.json"

# API
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")

# LLM
LLM_MODEL = "groq/compound"
LLM_TEMPERATURE = 0.7
```

### `.streamlit/config.toml`

Configuration Streamlit :

```toml
[client]
showErrorDetails = false

[server]
headless = true
runOnSave = true

[theme]
primaryColor = "#FF6B35"
```

---

## 🧪 Tests

Lancer les tests :

```bash
pytest tests/
```

Exemples de tests :

```bash
pytest tests/test_analyzer.py     # Tests de détection
pytest tests/test_parser.py       # Tests du parser
pytest tests/test_llm.py          # Tests LLM
```

---

## 📚 Documentation Complète

- [**QUICK_START.md**](docs/QUICK_START.md) - Guide de démarrage (3 façons de lancer)
- [**EXAMPLES.md**](docs/EXAMPLES.md) - Exemples d'utilisation détaillés
- [**PARSER_GUIDE.md**](docs/PARSER_GUIDE.md) - Documentation technique du parser AST
- [**STREAMLIT_GUIDE.md**](docs/STREAMLIT_GUIDE.md) - Guide de l'interface web

---

## 🐛 Dépannage

### Erreur: "Module not found: langchain.prompts"
✅ **Solution** : Upgrade vers langchain >= 0.2.0
```bash
pip install --upgrade 'langchain>=0.2.0'
```

### Erreur: "No module named 'tenacity.nap'"
✅ **Solution** : Installer tenacity compatible
```bash
pip install 'tenacity==8.2.3'
```

### Application Streamlit ne démarre pas
✅ **Solution** : Vérifier la variable `GROQ_API_KEY`
```bash
echo $GROQ_API_KEY  # Doit afficher votre clé
```

---

## 📊 Performance

| Métrique | Valeur |
|---|---|
| Temps analyse (~1000 lignes) | ~2-3 sec |
| Règles testées | 15 |
| Recommandations AI | ~5-10 sec |
| Max lignes supportées | Illimité |

---

## 🤝 Contribution

Pour améliorer le projet :

1. **Créez une branche** : `git checkout -b feature/ma-feature`
2. **Faites vos modifications**
3. **Testez** : `pytest tests/`
4. **Committez** : `git commit -m "Ajout: ma-feature"`
5. **Pushez** : `git push origin feature/ma-feature`

---

## 📄 Licence

MIT License - Libre d'utilisation

---

## 👥 Support

- 📧 Email: contact@sparkoptimizer.dev
- 🐛 Issues: [GitHub Issues](https://github.com/sparkoptimizer/issues)
- 💬 Discussions: [GitHub Discussions](https://github.com/sparkoptimizer/discussions)

---

## 🎉 Remerciements

- **Groq** pour l'API LLM rapide
- **Streamlit** pour l'interface web
- **LangChain** pour l'intégration IA

---

## 📈 Roadmap

- [ ] Support PySpark SQL
- [ ] Dashboard d'analyse historique
- [ ] Intégration GitHub Actions
- [ ] Recommandations temps réel
- [ ] Support Scala Spark

---

**Version**: 1.0.0 | **Dernière mise à jour**: 7 avril 2026

Fait avec ❤️ pour la communauté Spark

# Obtenir recommandations IA
recommendations = analyzer.get_ai_recommendations(spark_code)

# Analyse complète
report = analyzer.analyze_and_report(spark_code)
analyzer.print_report(report)
```

## 📊 Règles Disponibles (14 règles)

| ID | Nom | Sévérité | Catégorie |
|----|----|----------|-----------|
| SHUFFLE_001 | Unnecessary Shuffling | High | Performance |
| UDF_001 | Python/Scala UDF Usage | High | Performance |
| CACHE_001 | Excessive Caching | Medium | Memory |
| SKEW_001 | Data Skew | High | Performance |
| LOOP_001 | Loops in Spark Code | High | Performance |
| COLLECT_001 | Collect on Large Data | Critical | Performance |
| BROADCAST_001 | Missing Broadcast Join | Medium | Performance |
| FILTER_001 | Filter After Expensive Op | Medium | Performance |
| REPARTITION_001 | Frequent Repartitioning | Medium | Performance |
| PARTITION_001 | Unoptimized Partitioning | Medium | Performance |
| WINDOW_001 | Window Function Issues | Medium | Performance |
| NULL_001 | Null Handling Issues | Medium | Data Quality |
| MEMORY_001 | Excessive Memory Usage | High | Memory |
| CONFIG_001 | Suboptimal Configuration | Medium | Configuration |

## 🔧 Installation

```bash
pip install langchain langchain-groq python-dotenv
```

## 📝 Structure des Fichiers

```
SparkOptimizor/
├── llm.py                 # Classe SparkCodeAnalyzer
├── spark_rules.json       # Définition des règles
├── example_analysis.py    # Exemple d'utilisation
└── .env                   # Clés API (non commitées)
```

## 🎯 Améliorations Futures

- [ ] Intégration avec AST analysis
- [ ] Détection de patterns avancés
- [ ] Cache des analyses
- [ ] Rapport en HTML
- [ ] API REST
- [ ] Dashboard Web
- [ ] Support multi-langage (Scala, Java)
- [ ] Métriques de performance

## 📌 Notes

- Les recommandations IA sont générées en temps réel par Groq
- La température du LLM est réglée à 0.7 pour un équilibre entre créativité et fiabilité
- Le code limité à 2000 caractères pour les API LLM
- Support du Français pour les recommandations détaillées
