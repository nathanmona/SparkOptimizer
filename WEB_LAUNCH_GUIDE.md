# 🌐 Guide Complet: Lancer Spark Optimizer sur le Web

## ✅ Méthode 1: Lancer Localement (Recommandé pour Démarrer)

### Étapes:

1. **Ouvrez un Terminal/PowerShell**
```powershell
cd C:\Users\nathan.mbuma.mona\Documents\SparkOptimizor
```

2. **Lancez l'application:**
```powershell
streamlit run streamlit_app.py
```

3. **Attendez le message:**
```
  You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

4. **Ouvrez dans votre navigateur:**
   - Cliquez sur le lien ou tapez `http://localhost:8501`

---

## 🌍 Méthode 2: Accès sur Réseau Local

Pour accéder depuis un autre appareil sur le **même réseau wifi**:

1. **Lancez avec configuration réseau:**
```powershell
streamlit run streamlit_app.py --server.address 0.0.0.0
```

2. **Trouvez votre IP locale:**
```powershell
ipconfig
```

Cherchez: `IPv4 Address: 192.168.x.x`

3. **Accès depuis un autre appareil:**
```
http://192.168.x.x:8501
```

---

## ☁️ Méthode 3: Déployer sur Internet (Streamlit Cloud)

### Prérequis:
- Compte GitHub
- Code sur un repository GitHub

### Étapes:

1. **Poussez le code sur GitHub**
```bash
git init
git add .
git commit -m "Initial commit"
git push origin main
```

2. **Créez un compte Streamlit Cloud**
   - Allez sur https://share.streamlit.io
   - Connectez-vous avec votre compte GitHub

3. **Déployez votre app**
   - Cliquez sur "New app"
   - Sélectionnez votre repository
   - Choisissez le fichier: `streamlit_app.py`
   - Cliquez "Deploy"

4. **Accès public:**
   ```
   https://your-username-spark-optimizer.streamlit.app
   ```

---

## 🐳 Méthode 4: Avec Docker (Avancé)

### Créez un Dockerfile:

```dockerfile
FROM python:3.10-slim

WORKDIR /app

COPY requirements_streamlit.txt .
RUN pip install -r requirements_streamlit.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "streamlit_app.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

### Lancez avec Docker:

```bash
docker build -t spark-optimizer .
docker run -p 8501:8501 spark-optimizer
```

Accès: `http://localhost:8501`

---

## 🏢 Méthode 5: Serveur Production (Heroku/Railway)

### Avec Railway (Plus simple):

1. **Créez un dépôt GitHub** avec votre code

2. **Inscrivez-vous sur https://railway.app**

3. **Connectez votre GitHub**

4. **Railway détecte automatiquement Streamlit**

5. **Votre app est en ligne!**

---

## ⚙️ Configuration Streamlit Recommandée

Créez un fichier `.streamlit/config.toml`:

```toml
[client]
showErrorDetails = false

[logger]
level = "info"

[theme]
primaryColor = "#FF6B35"
backgroundColor = "#FFFFFF"
secondaryBackgroundColor = "#F0F2F6"
textColor = "#262730"
font = "sans serif"

[server]
headless = true
runOnSave = true
maxUploadSize = 50
```

---

## 📊 Checklist Démarrage Rapide

- [ ] Installez les dépendances: `pip install -r requirements_streamlit.txt`
- [ ] Vérifiez la clé API Groq dans `.env`
- [ ] Vérifiez `spark_rules.json` existe
- [ ] Lancez: `streamlit run streamlit_app.py`
- [ ] Ouvrez: `http://localhost:8501`
- [ ] Testez avec l'exemple pré-fait

---

## 🔧 Paramètres Streamlit Utiles

```bash
# Changer le port
streamlit run streamlit_app.py --server.port 8502

# Désactiver le cache
streamlit run streamlit_app.py --client.toolbarMode minimal

# Mode production
streamlit run streamlit_app.py --logger.level=error
```

---

## 🐛 Dépannage

### Le port 8501 est occupé
```bash
streamlit run streamlit_app.py --server.port 8502
```

### Erreur: "No module named streamlit"
```bash
pip install streamlit
```

### L'API Groq ne fonctionne pas
- Vérifiez la clé API dans `.env`
- Redémarrez l'application

### Lenteur d'analyse
- L'API Groq peut prendre quelques secondes
- Utilisez du code plus court pour tester

---

## 📱 Accès Mobile

1. **Lancez l'app sur votre PC:**
```bash
streamlit run streamlit_app.py --server.address 0.0.0.0
```

2. **Sur votre téléphone (même wifi):**
   - Ouvrez le navigateur
   - Allez à: `http://192.168.x.x:8501`

---

## 🎯 Résumé des URLs

| Localisation | URL |
|------------|-----|
| Même ordinateur | `http://localhost:8501` |
| Même réseau | `http://192.168.x.x:8501` |
| Internet (Cloud) | `https://app-name.streamlit.app` |
| Docker local | `http://localhost:8501` |

---

## 💡 Conseils

1. **Pour développement:** Utilisez la Méthode 1 (local)
2. **Pour démo d'équipe:** Utilisez la Méthode 2 (réseau local)
3. **Pour production:** Utilisez Méthode 3, 4 ou 5 (déploiement)
4. **Pour tests rapides:** Lancez avec `streamlit run streamlit_app.py`
