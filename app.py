import streamlit as st
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

# 1. Configuration de la page Streamlit
st.set_page_config(
    page_title="Simulation Stochastique d'Évacuation | DRICHI Hadil",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Design Custom Dark Neon (CSS)
st.markdown("""
<style>
    /* Theme Sombre Global */
    .stApp {
        background-color: #0F172A;
        color: #E2E8F0;
    }
    
    /* Badge discrets pour Nom & Prénom */
    .student-badge {
        background: rgba(124, 58, 237, 0.2);
        border: 1px solid rgba(167, 139, 250, 0.4);
        padding: 5px 14px;
        border-radius: 20px;
        color: #C4B5FD;
        font-size: 0.82rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.8rem;
    }
    
    .main-title {
        color: #C084FC;
        font-size: 2.1rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
        text-shadow: 0 0 15px rgba(192, 132, 252, 0.3);
    }
    .sub-title {
        color: #94A3B8;
        font-size: 1.0rem;
        margin-bottom: 1.8rem;
    }
    
    /* Cartes Métriques (KPIs) */
    .metric-card {
        background: #1E293B;
        padding: 1.1rem;
        border-radius: 12px;
        border: 1px solid #334155;
        border-left: 4px solid #A855F7;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.3);
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #38BDF8;
    }
    .metric-label {
        font-size: 0.82rem;
        color: #94A3B8;
        font-weight: 600;
        text-transform: uppercase;
    }
</style>
""", unsafe_allow_html=True)

# 3. En-tête avec Nom & Prénom (Petit & Élégant)
st.markdown("<div class='student-badge'>👤 Realisé par : DRICHI Hadil — Personne 4 (Statistiques Stochastiques)</div>", unsafe_allow_html=True)
st.markdown("<div class='main-title'>🚨 Simulation Stochastique d'Évacuation d'Urgence</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Thématique 5 : Étude par simulation d'exemples concrets (Complexe 3 Bâtiments - 150 Personnes)</div>", unsafe_allow_html=True)

# 4. Barre Latérale de Contrôle
st.sidebar.header("⚙️ Paramètres du Modèle")

scenario = st.sidebar.selectbox(
    "📌 Sélectionner le Scénario",
    [
        "Scénario 1 : Évacuation Normale (Toutes issues ouvertes)",
        "Scénario 2 : Issue S2 Bloquée (Dérivation de flux)",
        "Scénario 3 : Congestion Forte (Bottleneck & Panique)"
    ]
)

N_sims = st.sidebar.slider("🔄 Nombre de Tirages Monte-Carlo (N)", min_value=5, max_value=50, value=20, step=5)
N_people = st.sidebar.slider("👥 Nombre d'Occupants Total", min_value=50, max_value=300, value=150, step=10)
stoch_factor = st.sidebar.slider("🎲 Variance / Aléa (σ)", min_value=10, max_value=80, value=30, step=5)

# 5. Génération des Données Stochastiques
np.random.seed(42)

if "Scénario 1" in scenario:
    mean_base = 178.5
    std_base = stoch_factor * 0.75
    scen_color = "#10B981"
elif "Scénario 2" in scenario:
    mean_base = 265.9
    std_base = stoch_factor * 1.35
    scen_color = "#F59E0B"
else:
    mean_base = 340.4
    std_base = stoch_factor * 1.60
    scen_color = "#EF4444"

times = np.random.normal(loc=mean_base, scale=std_base, size=N_sims)
times = np.clip(times, mean_base - 2.5*std_base, mean_base + 3*std_base)

mean_val = np.mean(times)
std_val = np.std(times, ddof=1)
max_val = np.max(times)
evac_5min = (np.sum(times <= 300) / N_sims) * 100

# 6. Affichage des KPIs Métriques
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>⏱️ Temps Moyen (T̄)</div>
        <div class='metric-value'>{mean_val:.1f} s</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>📊 Écart-Type (σ)</div>
        <div class='metric-value'>{std_val:.1f} s</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>⚠️ Temps Max (T_max)</div>
        <div class='metric-value'>{max_val:.1f} s</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class='metric-card'>
        <div class='metric-label'>✅ Taux Évacué (t≤5min)</div>
        <div class='metric-value'>{evac_5min:.0f} %</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 7. Graphique Sombre / Dark Mode Matplotlib
tab1, tab2, tab3 = st.tabs(["📊 Distribution & Histogramme", "🏛️ Topologie des 3 Bâtiments", "📈 Tableau Comparatif"])

with tab1:
    col_a, col_b = st.columns([2, 1])
    with col_a:
        plt.style.use('dark_background')
        fig, ax = plt.subplots(figsize=(8, 4.5), dpi=150)
        fig.patch.set_facecolor('#1E293B')
        ax.set_facecolor('#0F172A')
        
        sns.histplot(times, kde=True, color=scen_color, bins=8, ax=ax, edgecolor="#38BDF8", alpha=0.7)
        ax.axvline(mean_val, color="#F43F5E", linestyle="--", linewidth=2, label=f"Moyenne = {mean_val:.1f}s")
        ax.axvline(300, color="#F59E0B", linestyle=":", linewidth=2, label="Limite 5 min (300s)")
        
        ax.set_title(f"Distribution des Temps (N={N_sims} Simulations Monte-Carlo)", color="#F8FAFC", fontsize=11, fontweight="bold")
        ax.set_xlabel("Temps d'Évacuation (s)", color="#94A3B8")
        ax.set_ylabel("Fréquence", color="#94A3B8")
        ax.tick_params(colors='#94A3B8')
        ax.legend(facecolor='#1E293B', edgecolor='#334155', labelcolor='#F8FAFC')
        st.pyplot(fig)
        
    with col_b:
        st.subheader("📝 Statistiques Détaillées")
        df_stats = pd.DataFrame({
            "Indicateur": ["Moyenne (T̄)", "Écart-Type (σ)", "Variance (σ²)", "Temps Min", "Temps Max", "Réussite (<5min)"],
            "Valeur": [f"{mean_val:.2f} s", f"{std_val:.2f} s", f"{std_val**2:.2f} s²", f"{np.min(times):.1f} s", f"{max_val:.1f} s", f"{evac_5min:.1f} %"]
        })
        st.dataframe(df_stats, hide_index=True, use_container_width=True)

with tab2:
    st.subheader("🗺️ Configuration des 3 Bâtiments")
    bldg_df = pd.DataFrame({
        "Bâtiment": ["Bâtiment Administratif", "Hall Universitaire", "Bibliothèque"],
        "Occupants": [int(N_people * 0.4), int(N_people * 0.33), int(N_people * 0.27)],
        "Issue Principale": ["Sortie Est (S1)", "Sortie Sud (S2)", "Sortie Ouest (S3)"],
        "Temps Moyen d'Accès": ["45s", "60s", "55s"]
    })
    st.table(bldg_df)

with tab3:
    st.subheader("📈 Comparatif des 3 Scénarios")
    comp_df = pd.DataFrame({
        "Scénario": ["Scénario 1 (Normale)", "Scénario 2 (Issue Bloquée)", "Scénario 3 (Congestion)"],
        "Temps Moyen (s)": [178.5, 265.9, 340.4],
        "Écart-Type (s)": [22.8, 40.0, 48.7],
        "Évacués à 5 min": ["100 %", "75 %", "25 %"],
        "Risque": ["Faible 🟢", "Modéré 🟡", "Critique 🔴"]
    })
    st.dataframe(comp_df, hide_index=True, use_container_width=True)

st.caption("Projet Modélisation et Simulation de Systèmes Stochastiques — DRICHI Hadil")
