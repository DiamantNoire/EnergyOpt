import streamlit as st
import plotly.graph_objects as go
import numpy as np


def math_page():
    """Page d'explication des concepts mathématiques"""

    # CSS personnalisé pour augmenter la zone d'affichage des formules
    st.markdown("""
    <style>
        /* Augmenter l'espace des formules LaTeX */
        .katex-display {
            font-size: 1.3em !important;
            padding: 1.5rem 0 !important;
            margin: 1.5rem 0 !important;
        }
        .katex {
            font-size: 1.2em !important;
        }
        /* Augmenter le padding global */
        .stMarkdown {
            font-size: 1.05em;
        }
        /* Augmenter l'espace dans les en-têtes */
        h2 {
            margin-top: 2rem !important;
            margin-bottom: 1.5rem !important;
            font-size: 1.8em !important;
        }
        h3 {
            margin-top: 1.5rem !important;
            margin-bottom: 1rem !important;
            font-size: 1.4em !important;
        }
    </style>
    """, unsafe_allow_html=True)

    st.title("🔬 Concepts Mathématiques")
    st.markdown("Comprendre les modèles et méthodes utilisés dans EnergyOpt")

    # Navigation par sections
    topic = st.selectbox(
        "Sélectionnez un concept",
        [
            "📊 Statistiques descriptives",
            "📈 Séries temporelles",
            "🎲 Processus stochastiques",
            "🎯 Black-Scholes adapté",
            "⚡ Jump Diffusion",
            "🎰 Monte Carlo",
            "💡 Règles de décision"
        ]
    )

    if topic == "📊 Statistiques descriptives":
        st.header("Statistiques Descriptives")

        st.markdown("""
        ## Moments statistiques

        Les moments statistiques décrivent les propriétés d'une distribution de probabilité.

        ### 1. Moyenne (First Moment)
        La valeur moyenne de la série :
        """)

        st.latex(r"\mu = \frac{1}{n} \sum_{i=1}^{n} x_i")

        st.markdown("**Utilité** : Identifie le niveau de prix moyen")

        st.markdown("### 2. Variance et Écart-Type (Second Moment)")
        st.latex(r"\sigma^2 = \frac{1}{n} \sum_{i=1}^{n} (x_i - \mu)^2")
        st.latex(r"\sigma = \sqrt{\sigma^2}")

        st.markdown("**Utilité** : Mesure la dispersion des prix autour de la moyenne")

        st.markdown("### 3. Asymétrie - Skewness (Third Moment)")
        st.latex(r"\text{Skewness} = \frac{E[(X - \mu)^3]}{\sigma^3}")

        st.markdown("""
        - **Skewness > 0** : Distribution asymétrique vers la droite (queues épaisses à droite)
        - **Skewness < 0** : Distribution asymétrique vers la gauche
        - **Skewness ≈ 0** : Distribution symétrique

        **Pour l'énergie** : Les pics de prix à la hausse créent souvent une asymétrie positive
        """)

        st.markdown("### 4. Aplatissement - Kurtosis (Fourth Moment)")
        st.latex(r"\text{Kurtosis} = \frac{E[(X - \mu)^4]}{\sigma^4}")

        st.markdown("""
        - **Kurtosis = 3** : Distribution normale (excès = 0)
        - **Kurtosis > 3** : Queues épaisses (fat tails) - événements extrêmes plus fréquents
        - **Kurtosis < 3** : Queues fines

        **Important pour l'énergie** : Les marchés d'énergie ont souvent un kurtosis élevé
        (queues épaisses) à cause des spikes de prix imprévisibles
        """)

        st.markdown("### Pourquoi c'est crucial pour l'énergie")

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            ✅ **Avantages d'ignorer ces moments** :
            - Les modèles gaussiens sont simples
            - Black-Scholes classique suffit
            - Calculs rapides

            ❌ **Désavantages** :
            - Sous-estime les risques extrêmes
            - Mauvaise pricing des options
            - Décisions non optimales
            """)

        with col2:
            st.markdown("""
            ✅ **Avantages d'utiliser les moments** :
            - Capture la vraie distribution
            - Meilleure gestion du risque
            - Pricing plus académique
            - Détection des anomalies

            💡 EnergyOpt utilise
            ces 4 moments pour calibrer
            les paramètres du modèle
            """)

    elif topic == "📈 Séries temporelles":
        st.header("Modèles de Séries Temporelles")

        st.markdown("""
        ## ARIMA (AutoRegressive Integrated Moving Average)

        Modèle classique pour les séries temporelles avec trend et saisonnalité :
        """)

        st.latex(r"\Delta^d y_t = c + \sum_{i=1}^{p} \phi_i \Delta^d y_{t-i} + \sum_{j=1}^{q} \theta_j \epsilon_{t-j} + \epsilon_t")

        st.markdown("""
        - **AR(p)** : Component auto-régressif (dépend du passé)
        - **I(d)** : Intégration (nombre de différenciations)
        - **MA(q)** : Component moyenne mobile

        **Pour EnergyOpt** :
        - Détecte les patterns saisonniers (pic journaliers)
        - Capture les trends court-terme
        - Utilisé comme baseline de prévision
        """)

        st.markdown("""
        ## GARCH (Generalized AutoRegressive Conditional Heteroskedasticity)

        Pour modéliser la volatilité changeante :
        """)

        st.latex(r"\sigma_t^2 = \omega + \sum_{i=1}^{p} \alpha_i \epsilon_{t-i}^2 + \sum_{j=1}^{q} \beta_j \sigma_{t-j}^2")

        st.markdown("""
        **Avantage** : Capture les "volatility clusters" (périodes de forte volatilité)

        **Application énergétique** :
        - Prix volatiles après des pics
        - Volatilité augmente lors de pics de demande
        - GARCH capture cet effet clustering
        """)

    elif topic == "🎲 Processus stochastiques":
        st.header("Processus Stochastiques")

        st.markdown("""
        ## Mouvement Brownien (Wiener Process)

        Processus fondamental en finance :
        """)

        st.latex(r"dW_t = \epsilon_t dt^{0.5}, \quad \epsilon_t \sim \mathcal{N}(0,1)")

        st.markdown("Propriétés :")
        st.markdown("""
        - Incréments indépendants
        - Distribution normale
        - Variation quadratique = dt
        """)

        st.markdown("""
        ## Diffusion Géométrique Brownienne (GBM)

        Modèle classique pour les prix :
        """)

        st.latex(r"dS_t = \mu S_t dt + \sigma S_t dW_t")

        st.markdown("""
        **Solution analytique (Itô)** :
        """)

        st.latex(r"S_t = S_0 \exp\left((\mu - \frac{\sigma^2}{2})t + \sigma W_t\right)")

        st.markdown("""
        **Avantages** :
        - Modèle positif (prices > 0)
        - Propriété d'absence d'arbitrage
        - Rendements log-normaux

        **Limitations pour l'énergie** :
        - N'explique pas les spikes
        - Assume rendements gaussiens
        - Pas de salto (jumps)
        """)

    elif topic == "🎯 Black-Scholes adapté":
        st.header("Black-Scholes pour l'Énergie")

        st.markdown("""
        ## Formule Black-Scholes Standard

        Pour une option call européenne :
        """)

        st.latex(r"C = S_0 \mathcal{N}(d_1) - K e^{-rT} \mathcal{N}(d_2)")

        st.markdown("""
        Où :
        """)

        st.latex(r"d_1 = \frac{\ln(S_0/K) + (r + \sigma^2/2)T}{\sigma\sqrt{T}}")

        st.latex(r"d_2 = d_1 - \sigma\sqrt{T}")

        st.markdown("""
        ## Adaptations pour l'Énergie

        ### 1. Volatilité stochastique
        Au lieu de σ constant :
        """)

        st.latex(r"\sigma_t \text{ est régulée par GARCH ou Heston}")

        st.markdown("""
        ### 2. Rendements non-gaussiens
        Intégrer skewness et kurtosis :
        """)

        st.latex(r"r_t \sim \text{Distribution avec queues épaisses (t-Student, NIG)}")

        st.markdown("""
        ### 3. Coûts de stockage et de cycle
        """)

        st.latex(r"\text{Valeur avec coûts} = C - c_\text{charge} - c_\text{cycle}")

        st.markdown("""
        ## Formule EnergyOpt

        **Décision** : Vendre si
        """)

        st.latex(r"P_\text{current} > E[P_\text{future}] - \lambda\sigma_t - \text{prime_risque}")

        st.markdown("""
        Où :
        - $E[P_{future}]$ = Prix future simulé (Monte Carlo)
        - $\\lambda$ = Coefficient de sensibilité à la volatilité
        - prime_risque = Marge de sécurité de l'utilisateur
        """)

    elif topic == "⚡ Jump Diffusion":
        st.header("Modèle Jump Diffusion (Merton)")

        st.markdown("""
        ## Besoin : Spikes de prix

        Black-Scholes standard ne capture pas les sauts comme :
        - Pics de demande soudains
        - Contraintes d'offre
        - Événements météo extrêmes

        ## Équation Jump Diffusion
        """)

        st.latex(r"dS_t = \mu S_t dt + \sigma S_t dW_t + (J-1)S_t dN_t")

        st.markdown("""
        - $dW_t$ = Mouvement brownien
        - $dN_t$ = Processus de Poisson (sauts)
        - $J$ = Taille du saut

        ## Paramètres EnergyOpt
        """)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            - λ = 0.2 : Probabilité de saut par jour
            - μ_jump = 0.02 : Moyenne des sauts (2%)
            - σ_jump = 0.08 : Volatilité des sauts
            """)

        with col2:
            st.markdown("""
            **Interprétation** :
            - 20% de chance de saut par jour
            - Sauts en moyenne +2%
            - Sauts std = 8%
            """)

        st.markdown("""
        ## Simulation de jalus
        """)

        # Exemple de trajectoire avec jumps
        np.random.seed(42)
        t = np.linspace(0, 30, 300)
        jumps = np.random.poisson(0.2, len(t))
        dt = t[1] - t[0]

        st.code("""
# Simulating jump diffusion
prices = [100]
for i in range(1, len(t)):
    dW = np.random.normal(0, np.sqrt(dt))
    jump = np.random.exponential(0.02) * (np.random.binomial(1, 0.2 * dt))
    dS = 0.05 * prices[-1] * dt + 0.15 * prices[-1] * dW + jump * prices[-1]
    prices.append(max(prices[-1] + dS, 0))
""", language="python")

    elif topic == "🎰 Monte Carlo":
        st.header("Simulation Monte Carlo")

        st.markdown("""
        ## Principe

        Générer N trajectoires de prix futurs et calculer l'espérance.
        """)

        st.latex(r"E[S_T] \approx \frac{1}{N} \sum_{i=1}^{N} S_T^{(i)}")

        st.markdown("""
        ## Algorithme EnergyOpt

        1. **Estimer paramètres** du modèle sur les données historiques :
           - μ (drift), σ (volatilité)
           - λ, μ_jump, σ_jump (paramètres de saut)

        2. **Générer Z ~ N(0,1)** pour chaque pas de temps

        3. **Simuler trajectoire** :
        """)

        st.latex(r"S_{t+\Delta t} = S_t \exp\left((\mu - \frac{\sigma^2}{2})\Delta t + \sigma\sqrt{\Delta t} Z + J\right)")

        st.markdown("""
        4. **Répéter N fois** (typiquement 100-1000 pas de temps)

        5. **Calculer statistiques** :
           - Moyenne : $E[S_T]$
           - Quantiles : percentiles 10%, 50%, 90%
           - Probabilité de monter/descendre

        ## Avantages
        """)

        col1, col2 = st.columns(2)
        with col1:
            st.markdown("""
            ✅ Flexibilité : Gère jumps, volatilité stochastique
            ✅ Généralité : Pas de formule fermée nécessaire
            ✅ Couverture : Couvre vraiment l'espace des scénarios
            """)

        with col2:
            st.markdown("""
            ❌ Coût computationnel : N trajectoires × M pas
            ❌ Bruit statistique : Besoin de N grande
            ❌ Plus lent que formules analytiques
            """)

    elif topic == "💡 Règles de décision":
        st.header("Logique de Décision EnergyOpt")

        st.markdown("""
        ## Problème : Stocker ou Vendre ?

        ### Acteur : Opérateur de batterie
        """)

        st.latex(r"\text{Profit} = V_\text{futur} - c_\text{charge} - c_\text{cycle}")

        st.markdown("""
        ## Option 1 : Vendre maintenant
        """)

        st.latex(r"V_\text{sell} = P_\text{current} - c_\text{vente}")

        st.markdown("""
        ## Option 2 : Stocker et vendre plus tard
        """)

        st.latex(r"V_{hold} = E[P_{future}] - c_{charge}")

        st.markdown("""
        Où E[P_future] est calculée via Monte Carlo du modèle jump-diffusion.

        ## Critère avec Prime de Risque
        """)

        st.latex(r"\text{Seuil} = E[P_{future}] - c_{charge} - \lambda \sigma_t - \text{prime risque}")

        st.markdown("""
        **Décision finale** :
        - Si $P_{current} > \text{Seuil}$ → **VENDRE**
        - Sinon → **STOCKER**

        ### Formule développée :
        """)

        st.markdown("""
        $$\\text{Seuil} = E[P_{\\text{future}}] - c_{\\text{charge}} - \\lambda\\sigma_t - r_{\\text{premium}}$$
        """)

        st.markdown("""
        **Légende :**
        - $E[P_{\\text{future}}]$ = Espérance du prix futur (Monte Carlo)
        - $c_{\\text{charge}}$ = Coût de charge (€/MWh)
        - $\\lambda$ = Coefficient de sensibilité à la volatilité
        - $\\sigma_t$ = Volatilité courante
        - $r_{\\text{premium}}$ = Prime de risque (€/MWh)

        ## Facteurs intégrés

        1. **Volatilité courante** : $\lambda\sigma_t$
           - Prix volatiles → plus prudent (vendre plus tôt)
           - Prix stables → attendre plus longtemps

        2. **Prime de risque** : Configuration utilisateur
           - Investisseur averse au risque → prime élevée → vend plus tôt
           - Investisseur risk-seeking → prime basse → attend plus longtemps

        3. **Coûts de cycle** : Charger/décharger la batterie
           - Plus chers → moins de cycles → threshold plus haut

        ## Exemple Numérique
        """)

        example_data = {
            "Paramètre": [
                "Prix actuel (€/MWh)",
                "E[Prix futur] (€/MWh)",
                "Volatilité 24h",
                "Coût de charge (€/MWh)",
                "Prime de risque (€/MWh)",
                "λ (sensibilité vol)",
                "Seuil calculé",
                "Décision"
            ],
            "Valeur": [
                "50.0",
                "55.0",
                "0.15",
                "10.0",
                "5.0",
                "3.0",
                "50.75",
                "🟢 STOCKER (50.0 < 50.75)"
            ]
        }

        import pandas as pd
        st.table(pd.DataFrame(example_data))

        st.markdown("""
        Calcul du seuil :
        - E[future] = 55 €/MWh
        - Moins coût charge = 55 - 10 = 45 €/MWh
        - Moins risque vol = 45 - (3 × 0.15) = 44.55 €/MWh
        - Moins prime risque = 44.55 - 5 = 39.55 €/MWh

        ⚠️ Note : Les vrais seuils incluent aussi futures convexité et coûts dynamiques
        """)
