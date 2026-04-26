import streamlit as st


def default_config():
    return {
        "modele": {
            "arima_p": 1,
            "arima_d": 0,
            "arima_q": 1,
            "jump_lambda": 0.20,
            "jump_mu": 0.02,
            "jump_sigma": 0.08,
            "horizon": 6,
            "n_paths": 500,
        },
        "strategie": {
            "cost_charge": 10.0,
            "risk_premium": 5.0,
            "risk_profile": "neutre",
        },
        "source_donnees": {
            "pays": "FR",
            "use_entsoe": True,
            "entsoe_token": "",
        },
    }


def configuration_page():
    st.title("⚙️ Configuration EnergyOpt")
    st.markdown(
        "Configurez les paramètres du modèle, la stratégie de décision et la source de données."
    )

    if "energyopt_config" not in st.session_state:
        st.session_state.energyopt_config = default_config()

    config = st.session_state.energyopt_config

    with st.form("config_form"):
        st.subheader("🔧 Paramètres du modèle")
        col1, col2, col3 = st.columns(3)
        with col1:
            config["modele"]["arima_p"] = st.number_input("ARIMA p", min_value=0, max_value=5, value=config["modele"]["arima_p"])
            config["modele"]["arima_q"] = st.number_input("ARIMA q", min_value=0, max_value=5, value=config["modele"]["arima_q"])
        with col2:
            config["modele"]["arima_d"] = st.number_input("ARIMA d", min_value=0, max_value=2, value=config["modele"]["arima_d"])
            config["modele"]["horizon"] = st.slider("Horizon (heures)", 1, 24, config["modele"]["horizon"])
        with col3:
            config["modele"]["jump_lambda"] = st.number_input("λ (sauts/jour)", min_value=0.0, max_value=1.0, value=config["modele"]["jump_lambda"], step=0.01)
            config["modele"]["jump_mu"] = st.number_input("μ_jump", min_value=-1.0, max_value=1.0, value=config["modele"]["jump_mu"], step=0.01)
            config["modele"]["jump_sigma"] = st.number_input("σ_jump", min_value=0.0, max_value=1.0, value=config["modele"]["jump_sigma"], step=0.01)

        st.subheader("🎯 Stratégie de décision")
        config["strategie"]["cost_charge"] = st.number_input("Coût de charge (€/MWh)", min_value=0.0, value=config["strategie"]["cost_charge"], step=0.5)
        config["strategie"]["risk_premium"] = st.number_input("Prime de risque (€)", min_value=0.0, value=config["strategie"]["risk_premium"], step=0.5)
        config["strategie"]["risk_profile"] = st.selectbox(
            "Profil de risque",
            ["conservateur", "neutre", "agressif"],
            index=["conservateur", "neutre", "agressif"].index(config["strategie"]["risk_profile"])
        )

        st.subheader("🌍 Source de données")
        config["source_donnees"]["use_entsoe"] = st.checkbox("Utiliser ENTSO-E lorsque disponible", value=config["source_donnees"]["use_entsoe"])
        config["source_donnees"]["pays"] = st.selectbox(
            "Pays ENTSO-E",
            ["FR", "DE", "BE", "NL", "AT", "CH", "IT", "ES"],
            index=["FR", "DE", "BE", "NL", "AT", "CH", "IT", "ES"].index(config["source_donnees"]["pays"])
        )
        config["source_donnees"]["entsoe_token"] = st.text_input(
            "Token ENTSO-E (optionnel)",
            value=config["source_donnees"]["entsoe_token"],
            type="password",
        )

        submitted = st.form_submit_button("💾 Enregistrer la configuration")

    if submitted:
        st.success("Configuration enregistrée dans la session.")

    st.markdown("### Configuration actuelle")
    st.json(config)

    st.markdown("### Conseils de paramétrage")
    st.markdown(
        """
        - Augmentez `risk_premium` si vous voulez une stratégie plus prudente.
        - Diminuez `cost_charge` si votre batterie ou votre production est moins coûteuse.
        - Ajustez `horizon` selon la durée de stockage disponible.
        - Activez ENTSO-E pour des données réelles, mais conservez un fallback simulé pour les tests.
        """
    )

    with st.expander("📝 Notes techniques", expanded=False):
        st.markdown(
            """
            Les paramètres sont stockés localement dans la session Streamlit.
            Pour une solution de production, on peut également les sauvegarder dans un fichier JSON ou une base de données.
            Le token ENTSO-E est requis pour accéder aux données officielles si l'API est disponible.
            """
        )


if __name__ == "__main__":
    configuration_page()
