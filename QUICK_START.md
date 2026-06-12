# 🚀 LANCEMENT RAPIDE - SPARK OPTIMIZER

## ⚡ 3 Façons de Lancer l'App Web

### 🎯 **MÉTHODE 1: Le Plus Simple (Double-clic)**

```
Double-cliquez sur: launch_web.bat
```

✅ **Résultat:**
- ✓ Dépendances auto-installées
- ✓ App lancée automatiquement
- ✓ Navigateur ouvert à http://localhost:8501

---

### 🎯 **MÉTHODE 2: PowerShell (Plus d'infos)**

```powershell
.\launch_web.ps1
```

✅ **Résultat:**
- ✓ Affichage détaillé des vérifications
- ✓ Messages de statut colorés
- ✓ Navigateur ouvert automatiquement

---

### 🎯 **MÉTHODE 3: Terminal Manuel**

```powershell
# Installer les dépendances (une seule fois)
pip install -r requirements_streamlit.txt

# Lancer l'app
streamlit run streamlit_app.py
```

✅ **Résultat:**
- Accès à: `http://localhost:8501`

---

## 🌐 Après le Lancement

### ✅ Votre navigateur s'ouvre automatiquement

L'app Streamlit s'affiche avec:

1. **🔍 Onglet "Analyse"**
   - Collez votre code Spark
   - Cliquez "Analyser"

2. **📊 Onglet "Rapport"**
   - Voir violations détaillées
   - Recommandations IA
   - Export en JSON/TXT

3. **📚 Onglet "Règles"**
   - Référence des 14 règles
   - Filtrer par sévérité

---

## 🌍 Accès Distant (Même Réseau WiFi)

### Si vous êtes sur un autre PC/téléphone:

**Option 1: Modifier le lancement**
```powershell
streamlit run streamlit_app.py --server.address 0.0.0.0
```

**Option 2: Trouver votre IP**
```powershell
ipconfig
```

Cherchez: `IPv4 Address: 192.168.x.x`

**Option 3: Accès depuis l'autre appareil**
```
http://192.168.x.x:8501
```

---

## ❌ Problèmes Courants

### Port 8501 occupé?
```bash
streamlit run streamlit_app.py --server.port 8502
```

### AttributeError ou ModuleNotFoundError?
```bash
pip install --upgrade streamlit langchain langchain-groq
```

### L'API Groq ne fonctionne pas?
- Vérifiez la clé API dans `llm.py`
- Vérifiez connexion Internet

---

## 📂 Structure des Fichiers Nécessaires

```
SparkOptimizor/
├── streamlit_app.py          ✓ Interface web
├── llm.py                    ✓ Logique d'analyse
├── spark_rules.json          ✓ 14 Règles
├── requirements_streamlit.txt✓ Dépendances
├── launch_web.bat            ✓ Lancement facile
├── launch_web.ps1            ✓ Lancement PowerShell
└── .streamlit/config.toml    ✓ Config Streamlit
```

---

## 💡 Conseils

✓ **Première utilisation:** Utilisez `launch_web.bat`  
✓ **Problèmes:** Utilisez `launch_web.ps1` (plus d'infos)  
✓ **Développement:** Utilisez le terminal manuel  
✓ **Partager:** Utilisez `--server.address 0.0.0.0`  

---

## 🎯 Vous Êtes Prêt!

```
1️⃣  Double-cliquez launch_web.bat
2️⃣  Attendez le lancement
3️⃣  Analysez votre code Spark
4️⃣  Recevez les recommandations IA
5️⃣  Optimisez votre code!
```

**Bon optimisation! ⚡**
