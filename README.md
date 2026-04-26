# EnergyOpt MVP

Plateforme MVP de pricing et décision pour le marché de l’énergie basée sur ENTSO-E.

## Objectif
Aider traders, fournisseurs et opérateurs de batteries à décider:
- stocker ou vendre l’électricité
- produire maintenant ou attendre

## Architecture
- Backend Python / FastAPI
- Pipeline data ENTSO-E + calculs statistiques
- Module de décision reposant sur volatilité, scénarios Monte Carlo et jump diffusion

## Installation

```bash
python -m venv .venv
source .venv/bin/activate
pip install -U pip
pip install -e .
```

## Exécution

### Lancement complet (recommandé)
```bash
./start.sh
```

Cela lance automatiquement le backend API et le frontend Streamlit.

### Backend API uniquement
```bash
PYTHONPATH=src python3 -m energyopt.main
```

### Frontend Interface uniquement
```bash
python3 run_frontend.py
```

Ou directement :
```bash
PYTHONPATH=src streamlit run src/energyopt/frontend.py
```

## Déploiement sur Render

1. Pousser le dépôt sur GitHub.
2. Créer un service Docker sur Render.
3. Laisser Render détecter `Dockerfile` et `render.yaml`.
4. L’API démarrera sur le port `8000` avec la commande Uvicorn.

### Accès

```bash
curl "https://<votre-service>.onrender.com/recommendation?current_price=50&cost_charge=10&horizon=6"
```

## Exemple d’usage

### API
```bash
curl "http://127.0.0.1:8000/recommendation?current_price=50&cost_charge=10&horizon=6"
```

### Frontend
Interface web multi-pages avec navigation moderne :

**🏠 Page d'accueil :**
- Présentation de la plateforme avec statistiques clés
- Fonctionnalités principales mises en avant
- Cas d'usage pour différents acteurs du marché
- Design moderne avec effets visuels

**🎯 Page Décisions :**
- Outil interactif de prise de décision
- Paramètres ajustables en temps réel
- Graphiques des prix historiques et scénarios futurs
- Recommandations visuelles (stocker/vendre)
- Métriques statistiques détaillées
- Explication de la logique mathématique

**📊 Analyses (à venir) :**
- Analyses statistiques avancées
- Backtesting des stratégies
- Rapports de performance

**⚙️ Configuration (à venir) :**
- Paramétrage des modèles
- Connexion aux APIs externes
- Gestion des préférences utilisateur

Ouvrir http://localhost:8504 pour accéder à l'interface complète.

## 🧪 Tests

Exécuter les tests unitaires :
```bash
pytest tests/
```

Couverture des modules principaux :
- `test_model.py` : Tests des fonctions de modélisation
- `test_decision.py` : Tests des algorithmes de décision

## 📈 Améliorations Récentes

- **Cache intelligent** : Mise en cache des calculs coûteux avec TTL
- **Pagination des données** : Navigation dans les grands tableaux
- **Thème sombre/clair** : Sélecteur de thème dans la sidebar
- **Tests unitaires** : Couverture de test pour validation
- **Documentation** : README complet avec guides d'installation

## 🤝 Contribution

1. Fork le projet
2. Créer une branche feature (`git checkout -b feature/AmazingFeature`)
3. Commiter les changements (`git commit -m 'Add some AmazingFeature'`)
4. Push vers la branche (`git push origin feature/AmazingFeature`)
5. Ouvrir une Pull Request

## 📄 Licence

MIT License - voir le fichier [LICENSE](LICENSE) pour plus de détails.

## ⚠️ Disclaimer

Cet outil est fourni à des fins éducatives et de recherche. Les recommandations générées ne constituent pas des conseils financiers. Utilisez avec prudence et validez toujours avec des experts du domaine.
- `energyopt.api`

## Cas d’usage batterie
- modèle simple de décision `vendre maintenant` vs `attendre le pic`
- simulation de trajectoires de prix
- règles basées sur valeur attendue et prime de risque
