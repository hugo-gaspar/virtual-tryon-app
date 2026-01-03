# 🚀 Quick Start - Virtual Try-On

## ⚡ Démarrage Rapide (5 minutes)

### Étape 1: Obtenir une clé API Google (2 min)

1. Allez sur: https://makersuite.google.com/app/apikey
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Create API Key"
4. Copiez la clé générée

### Étape 2: Configuration (1 min)

```bash
# Ouvrez le fichier backend\.env avec un éditeur de texte
# Remplacez "your_api_key_here" par votre vraie clé API

GOOGLE_API_KEY=votre_vraie_clé_ici
```

### Étape 3: Lancement (2 min)

**Ouvrez 2 terminaux:**

#### Terminal 1 - Backend
```bash
# Double-cliquez sur: start-backend.bat
# Ou en ligne de commande:
.\start-backend.bat
```

Attendez de voir: `Uvicorn running on http://0.0.0.0:8000`

#### Terminal 2 - Frontend
```bash
# Double-cliquez sur: start-frontend.bat
# Ou en ligne de commande:
.\start-frontend.bat
```

Attendez de voir: `Local: http://localhost:3000/`

### Étape 4: Utilisation

1. Ouvrez votre navigateur: http://localhost:3000
2. Uploadez une photo de vous (ou trouvez une photo sur internet)
3. Uploadez une photo d'un vêtement
4. Cliquez sur "Essayer le vêtement"
5. Téléchargez le résultat !

---

## 🐧 Pour Linux/Mac

```bash
# Terminal 1
chmod +x start-backend.sh
./start-backend.sh

# Terminal 2 (nouveau terminal)
chmod +x start-frontend.sh
./start-frontend.sh
```

---

## ❗ Problèmes Fréquents

### "Module not found"
```bash
cd backend
pip install -r requirements.txt
```

### "Port already in use"
- Fermez les autres processus utilisant le port 8000 ou 3000
- Ou modifiez le port dans les fichiers de config

### "GOOGLE_API_KEY not found"
- Vérifiez que le fichier `backend/.env` existe
- Vérifiez que la clé API est correcte
- Redémarrez le backend

### Images ne se chargent pas
- Vérifiez que les deux serveurs (backend ET frontend) fonctionnent
- Vérifiez la console du navigateur (F12) pour les erreurs
- Essayez de rafraîchir la page

---

## 📁 Structure du Projet

```
virtual-tryon-app/
├── frontend/          # Application React
├── backend/           # API FastAPI
├── README.md          # Documentation complète
├── GUIDE_AMELIORATION.md  # Guide pour améliorer le projet
├── PRESENTATION.md    # Présentation pour portfolio
└── start-*.bat/sh     # Scripts de démarrage
```

---

## 🎯 Prochaines Étapes

Après avoir testé l'application:

1. **Lisez README.md** - Documentation complète
2. **Consultez GUIDE_AMELIORATION.md** - Comment améliorer le projet
3. **Explorez PRESENTATION.md** - Comment présenter ce projet

---

## 💡 Conseils

- Utilisez des images claires et bien éclairées
- Les photos en pied fonctionnent mieux
- Les vêtements sur fond blanc donnent de meilleurs résultats
- Soyez patient, le traitement peut prendre 10-30 secondes

---

## 📞 Besoin d'Aide ?

Consultez les fichiers de documentation:
- `README.md` - Guide complet
- `GUIDE_AMELIORATION.md` - Améliorations techniques
- `PRESENTATION.md` - Présentation du projet

Ou vérifiez:
- La console du backend pour les erreurs
- La console du navigateur (F12) pour les erreurs frontend

---

**Bon essayage ! 👕✨**

