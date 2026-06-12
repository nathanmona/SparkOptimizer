# 📁 Structure du Projet Spark Optimizer

## Vue d'ensemble de l'Architecture

```
SparkOptimizor/
├── src/                           # 📂 Code Source Principal
│   ├── __init__.py               # Package initialization
│   ├── analyzer.py               # 🔍 Détection des violations
│   ├── parser.py                 # 📊 Analyse AST Spark
│   ├── llm.py                    # 🤖 LLM Integration (Groq)
│   └── ui/                       # 💻 UI Module
│       ├── __init__.py
│       └── streamlit_app.py      # Streamlit Application
│
├── config/                        # ⚙️  Configuration Centralisée
│   ├── __init__.py               # Settings & Environment
│   └── .streamlit/
│       └── config.toml           # Streamlit Config
│
├── rules/                         # 📋 Définition des Règles
│   └── spark_rules.json          # 15 Règles d'Optimisation
│
├── tests/                         # 🧪 Tests Unitaires
│   ├── __init__.py
│   ├── test_analyzer.py          # Tests détection
│   ├── test_parser.py            # Tests parser
│   └── test_llm.py               # Tests LLM
│
├── docs/                          # 📚 Documentation
│   ├── QUICK_START.md            # Démarrage rapide
│   ├── EXAMPLES.md               # Exemples d'usage
│   ├── PARSER_GUIDE.md           # Doc parser
│   ├── STREAMLIT_GUIDE.md        # Doc UI
│   └── STRUCTURE.md              # Ce fichier
│
├── scripts/                       # 🔧 Scripts Utilitaires
│   ├── launch_web.bat            # Windows batch
│   ├── launch_web.ps1            # PowerShell
│   └── run_streamlit.ps1         # Streamlit runner
│
├── .streamlit/                    # 🔐 Config Streamlit
│   └── config.toml               # Paramètres runtime
│
├── requirements_streamlit.txt    # 📦 Dépendances Python
├── main.py                        # 🚀 CLI Entry Point
├── streamlit_app.py              # 🌐 Web Entry Point
├── README.md                      # 📖 Présentation projet
├── .gitignore                     # 🔇 Git ignore
└── venv/                          # 🐍 Virtual Environment
```

---

## 📂 Détails des Dossiers

### `src/` - Code Source

**Responsabilités:**
- Analyse et détection de violations
- Parsing du code Spark
- Intégration LLM
- Interface utilisateur

**Fichiers clés:**

| Fichier | Rôle |
|---------|------|
| `analyzer.py` | Détecte violations basées sur règles |
| `parser.py` | Parse AST du code Spark |
| `llm.py` | Génère recommandations IA |
| `ui/streamlit_app.py` | Interface web interactive |

---

### `config/` - Configuration

**Contient:**
- Paramètres globaux
- Chemins de fichiers
- Variables d'environnement
- Settings Streamlit

**Exemple `config/__init__.py`:**
```python
PROJECT_ROOT = Path(__file__).parent.parent
RULES_FILE = PROJECT_ROOT / "rules" / "spark_rules.json"
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
```

---

### `rules/` - Bases de Règles

**Fichier: `spark_rules.json`**

Structure des règles :
```json
{
  "rules": [
    {
      "id": "SHUFFLE_001",
      "name": "Unnecessary Shuffling",
      "severity": "High",
      "category": "Performance",
      "description": "...",
      "patterns": [...],
      "recommendation": "..."
    }
  ]
}
```

**15 Règles disponibles:**
- Performance (7 règles)
- Memory (2 règles)
- Code Quality (3 règles)
- Data Quality (2 règles)
- Storage (1 règle)

---

### `tests/` - Tests Unitaires

**Structure:**
```
tests/
├── test_analyzer.py      # Tests: RuleEngine, ViolationDetector
├── test_parser.py        # Tests: CodeParserEngine, SparkCodeAnalyzer
└── test_llm.py           # Tests: LLM integration
```

**Exécution:**
```bash
pytest tests/
pytest tests/test_analyzer.py -v
```

---

### `docs/` - Documentation

**Fichiers:**

| Fichier | Contenu |
|---------|---------|
| `QUICK_START.md` | 3 façons de lancer l'app |
| `EXAMPLES.md` | Exemples complets d'usage |
| `PARSER_GUIDE.md` | Documentation technique |
| `STREAMLIT_GUIDE.md` | Guide interface web |
| `STRUCTURE.md` | Architecture du projet |

---

### `scripts/` - Scripts Utilitaires

**Fichiers:**

| Fichier | Usage | OS |
|---------|-------|-----|
| `launch_web.bat` | Double-clic pour lancer | Windows |
| `launch_web.ps1` | PowerShell lancement | Windows |
| `run_streamlit.ps1` | Streaming direct | Windows |

---

## 🔄 Flux de Données

```
Code Spark Entrée
      ↓
   [Parser.py] → AST Analysis
      ↓
   [Analyzer.py] → Détecte violations
      ↓
   [LLM.py] → Génère recommandations IA
      ↓
   [Streamlit_app.py] → Affiche résultats
      ↓
   Rapport (JSON/TXT) → Export utilisateur
```

---

## 📊 Dépendances Principales

```
streamlit>=1.2.0          # Interface web
langchain>=0.2.0          # LLM orchestration
langchain-groq>=0.1.0     # Groq API
python-dotenv>=1.0.0      # Env vars
```

---

## 🔐 Variables d'Environnement

```bash
# .env file (non inclus par sécurité)
GROQ_API_KEY="gsk_..."

# Ou dans le code:
# llm.py ligne 13
XAI_API_KEY = "gsk_..."
```

---

## 🚀 Points d'Entrée

### 1. Streamlit (Recommandé)
```bash
streamlit run streamlit_app.py
```

### 2. CLI (Python)
```bash
python main.py
```

### 3. Import Python
```python
from src.llm import SparkCodeAnalyzer
analyzer = SparkCodeAnalyzer()
```

---

## 🧩 Intégration des Modules

```python
# Exemple d'utilisation complète
from src.analyzer import RuleEngine, ViolationDetector
from src.parser import CodeParserEngine
from src.llm import SparkCodeAnalyzer

# 1. Parser
parser = CodeParserEngine()
parsed = parser.parse(spark_code)

# 2. Règles
rule_engine = RuleEngine("rules/spark_rules.json")

# 3. Détection
detector = ViolationDetector(rule_engine)
violations = detector.analyze(parsed)

# 4. LLM
analyzer = SparkCodeAnalyzer()
recommendations = analyzer.get_ai_recommendations(spark_code)

# 5. Rapport
report = {
    "violations": violations,
    "ai_recommendations": recommendations
}
```

---

## ✨ Bonnes Pratiques

1. **Config centralisée** : Utilisez `config/__init__.py`
2. **Tests réguliers** : `pytest tests/`
3. **Documentation** : Maintenez les docstrings
4. **Logs** : Utilisez `logging` module
5. **Erreurs** : Gérez exceptions explicitement

---

## 🔄 Maintenance

**Mise à jour des dépendances:**
```bash
pip install --upgrade -r requirements_streamlit.txt
```

**Ajouter une nouvelle règle:**
1. Modifiez `rules/spark_rules.json`
2. Implémentez dans `analyzer.py`
3. Testez avec `pytest`

**Ajouter un test:**
```python
# tests/test_xxx.py
def test_new_feature():
    assert result == expected
```

---

**Dernière mise à jour:** 7 avril 2026
