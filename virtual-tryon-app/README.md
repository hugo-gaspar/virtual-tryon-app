# 👕 Virtual Try-On App

Application web d'essayage virtuel de vêtements utilisant l'intelligence artificielle pour permettre aux utilisateurs de visualiser des vêtements sur leurs photos.

![Version](https://img.shields.io/badge/version-1.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.8+-blue)
![React](https://img.shields.io/badge/react-18.3-blue)

## 📋 Table des Matières

- [Aperçu](#-aperçu)
- [Fonctionnalités](#-fonctionnalités)
- [Architecture](#-architecture)
- [Technologies](#-technologies)
- [Installation](#-installation)
- [Configuration](#-configuration)
- [Utilisation](#-utilisation)
- [Documentation](#-documentation)
- [Contribution](#-contribution)
- [Licence](#-licence)

## 🎯 Aperçu

Virtual Try-On est une application web moderne qui permet aux utilisateurs d'essayer virtuellement des vêtements en uploadant :
- Une photo d'eux-mêmes
- Une photo du vêtement souhaité

L'application génère ensuite une image composite montrant le résultat de l'essayage virtuel.

### 🚀 Démarrage Rapide

Pour lancer rapidement l'application, consultez le fichier **[QUICK_START.md](QUICK_START.md)** qui contient un guide en 5 minutes.

## ✨ Fonctionnalités

- 📸 **Upload d'images** : Interface intuitive pour charger vos photos
- 🎨 **Traitement IA** : Utilisation de l'intelligence artificielle pour le rendu
- 👀 **Prévisualisation en temps réel** : Visualisez vos images avant traitement
- ⬇️ **Téléchargement** : Sauvegardez vos résultats en haute qualité
- 🔄 **Réinitialisation rapide** : Recommencez facilement avec de nouvelles images
- 📱 **Interface responsive** : Fonctionne sur desktop, tablette et mobile
- ⚡ **Performance optimisée** : Traitement rapide des images

## 🏗️ Architecture

Le projet est divisé en deux parties principales :

```
virtual-tryon-app/
├── frontend/                 # Application React
│   ├── src/
│   │   ├── App.jsx          # Composant principal
│   │   ├── App.css          # Styles de l'application
│   │   └── main.jsx         # Point d'entrée React
│   ├── index.html           # Template HTML
│   ├── package.json         # Dépendances NPM
│   └── vite.config.js       # Configuration Vite
│
├── backend/                  # API FastAPI
│   ├── main.py              # API principale (mode demo)
│   ├── main_idm_vton.py     # Intégration IDM-VTON (avancé)
│   ├── main_simple.py       # Version simplifiée
│   ├── requirements.txt     # Dépendances Python
│   └── .env                 # Variables d'environnement
│
├── README.md                # Documentation complète (ce fichier)
├── QUICK_START.md           # Guide de démarrage rapide
└── test.html                # Page de test
```

### Architecture Technique

```
┌─────────────────┐         ┌──────────────────┐
│   React App     │  HTTP   │   FastAPI        │
│   (Frontend)    │────────▶│   (Backend)      │
│   Port: 3000    │         │   Port: 8000     │
└─────────────────┘         └──────────────────┘
        │                            │
        │                            │
        ▼                            ▼
   Vite Dev Server          Google Generative AI
                            / Replicate API
```

## 🛠️ Technologies

### Frontend
- **React 18.3** - Bibliothèque UI
- **Vite 5.3** - Build tool et dev server
- **Axios 1.6** - Client HTTP
- **CSS3** - Styling moderne

### Backend
- **FastAPI** - Framework web Python moderne
- **Uvicorn** - Serveur ASGI
- **Pillow** - Traitement d'images
- **Google Generative AI** - Intelligence artificielle
- **Replicate** - API pour modèles ML
- **Python-dotenv** - Gestion des variables d'environnement

## 📦 Installation

### Prérequis

- **Python 3.8+** installé sur votre machine
- **Node.js 16+** et **npm** installés
- **Git** (pour cloner le repository)
- Une clé API Google (voir Configuration)

### Étapes d'installation

1. **Cloner le repository**
```bash
git clone https://github.com/votre-username/virtual-tryon-app.git
cd virtual-tryon-app
```

2. **Installer les dépendances Backend**
```bash
cd backend
pip install -r requirements.txt
```

3. **Installer les dépendances Frontend**
```bash
cd frontend
npm install
```

## ⚙️ Configuration

### 1. Obtenir une clé API Google

1. Allez sur [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Connectez-vous avec votre compte Google
3. Cliquez sur "Create API Key"
4. Copiez la clé générée

### 2. Configuration du Backend

Créez un fichier `.env` dans le dossier `backend/` :

```env
GOOGLE_API_KEY=votre_clé_api_ici
```

**Important** : Ne partagez jamais votre clé API publiquement !

## 🚀 Utilisation

### Lancement de l'application

#### Méthode 1 : Scripts automatiques (Windows)

**Terminal 1 - Backend :**
```bash
.\start-backend.bat
```

**Terminal 2 - Frontend :**
```bash
.\start-frontend.bat
```

#### Méthode 2 : Scripts automatiques (Linux/Mac)

**Terminal 1 - Backend :**
```bash
chmod +x start-backend.sh
./start-backend.sh
```

**Terminal 2 - Frontend :**
```bash
chmod +x start-frontend.sh
./start-frontend.sh
```

#### Méthode 3 : Manuelle

**Terminal 1 - Démarrer le Backend :**
```bash
cd backend
python main.py
```

Attendez de voir : `Uvicorn running on http://0.0.0.0:8000`

**Terminal 2 - Démarrer le Frontend :**
```bash
cd frontend
npm run dev
```

Attendez de voir : `Local: http://localhost:3000/`

### Accéder à l'application

Ouvrez votre navigateur et allez sur : **http://localhost:3000**

### Utiliser l'application

1. 📸 **Uploadez votre photo** : Cliquez sur "Choisir une photo" dans la section "Votre Photo"
2. 👔 **Uploadez le vêtement** : Cliquez sur "Choisir un vêtement" dans la section "Vêtement"
3. ✨ **Lancez le traitement** : Cliquez sur "Essayer le vêtement"
4. ⏳ **Patientez** : Le traitement peut prendre 10-30 secondes
5. 🎉 **Visualisez le résultat** : L'image composite s'affiche
6. ⬇️ **Téléchargez** : Cliquez sur "Télécharger l'image" pour sauvegarder

### Conseils pour de meilleurs résultats

- ✅ Utilisez des images claires et bien éclairées
- ✅ Privilégiez les photos en pied
- ✅ Les vêtements sur fond blanc donnent de meilleurs résultats
- ✅ Évitez les images trop petites ou floues
- ✅ Assurez-vous que la personne est visible en entier

## 📚 Documentation

### Structure des endpoints API

#### `GET /`
Retourne les informations de l'API.

**Réponse :**
```json
{
  "message": "Virtual Try-On API",
  "version": "1.0.0",
  "status": "running"
}
```

#### `POST /api/tryon`
Endpoint principal pour le virtual try-on.

**Paramètres :**
- `person_image` (File) : Image de la personne
- `clothing_image` (File) : Image du vêtement

**Réponse :**
- Image PNG en streaming

#### `GET /api/health`
Vérification de l'état de santé de l'API.

**Réponse :**
```json
{
  "status": "healthy",
  "api_key_configured": true
}
```

### Versions disponibles

Le projet propose plusieurs implémentations :

1. **main.py** (Recommandé) : Version démo avec image composite
2. **main_simple.py** : Version simplifiée pour tests
3. **main_idm_vton.py** : Intégration IDM-VTON pour un vrai try-on (avancé)

Pour changer de version, modifiez le fichier appelé dans les scripts de démarrage.

## 🐛 Dépannage

### Erreur "Module not found"
```bash
cd backend
pip install -r requirements.txt
```

### Erreur "Port already in use"
- Fermez les processus utilisant les ports 8000 ou 3000
- Ou modifiez les ports dans les configurations

### Erreur "GOOGLE_API_KEY not found"
- Vérifiez que le fichier `backend/.env` existe
- Vérifiez que la clé API est correcte (pas d'espaces)
- Redémarrez le backend après modification

### Images ne se chargent pas
- Vérifiez que BACKEND et FRONTEND sont tous les deux démarrés
- Ouvrez la console du navigateur (F12) pour voir les erreurs
- Vérifiez que le backend écoute sur le bon port (8000)
- Essayez de rafraîchir la page

### Erreur CORS
- Assurez-vous que le frontend utilise le bon port du backend
- Vérifiez la configuration CORS dans `backend/main.py`

## 🔒 Sécurité

- ⚠️ Ne partagez jamais votre clé API Google
- ⚠️ Ajoutez `.env` dans `.gitignore` (déjà fait)
- ⚠️ En production, utilisez HTTPS
- ⚠️ Limitez la taille des fichiers uploadés
- ⚠️ Validez les types de fichiers côté serveur

## 🚀 Améliorations Futures

### Court terme
- [ ] Ajouter des exemples de photos prédéfinies
- [ ] Améliorer le feedback utilisateur pendant le traitement
- [ ] Ajouter un système de cache pour les résultats
- [ ] Optimiser la taille des images uploadées

### Moyen terme
- [ ] Intégrer IDM-VTON pour un vrai essayage virtuel
- [ ] Ajouter un historique des essayages
- [ ] Permettre l'ajustement de la position du vêtement
- [ ] Support de vidéos

### Long terme
- [ ] Application mobile (React Native)
- [ ] Essayage en temps réel avec webcam
- [ ] Recommandations de vêtements basées sur l'IA
- [ ] Intégration e-commerce

Consultez **GUIDE_AMELIORATION.md** pour plus de détails techniques.

## 🤝 Contribution

Les contributions sont les bienvenues ! Pour contribuer :

1. Fork le projet
2. Créez une branche pour votre feature (`git checkout -b feature/AmazingFeature`)
3. Committez vos changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrez une Pull Request

### Guidelines de contribution

- Écrivez du code propre et commenté
- Suivez les conventions de nommage existantes
- Ajoutez des tests si possible
- Mettez à jour la documentation

## 📄 Licence

Ce projet est sous licence MIT. Voir le fichier `LICENSE` pour plus de détails.

## 👥 Auteurs

- **Votre Nom** - *Développement initial* - [Votre GitHub](https://github.com/votre-username)

## 🙏 Remerciements

- Google Generative AI pour l'API
- IDM-VTON pour le modèle de try-on
- La communauté React et FastAPI
- Tous les contributeurs

## 📞 Support

Pour toute question ou problème :

- 📧 Email : hugo.gaspar@etu.u-pec.fr
- 🐛 Issues : [GitHub Issues](https://github.com/votre-username/virtual-tryon-app/issues)
- 💬 Discussions : [GitHub Discussions](https://github.com/votre-username/virtual-tryon-app/discussions)

## 🔗 Liens Utiles

- [Documentation FastAPI](https://fastapi.tiangolo.com/)
- [Documentation React](https://react.dev/)
- [Google AI Studio](https://makersuite.google.com/)
- [IDM-VTON Paper](https://arxiv.org/abs/2403.05139)

---

**⭐ Si ce projet vous a aidé, n'hésitez pas à lui donner une étoile sur GitHub !**

Développé avec ❤️ et ☕

