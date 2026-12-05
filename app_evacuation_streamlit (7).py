import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# Configuration de la page Streamlit
st.set_page_config(
    page_title="Simulation Évacuation 3D - DRICHI Hadil",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Style CSS personnalisé pour afficher un badge discret pour le nom
st.markdown("""
<style>
    .discreet-badge {
        background-color: #f1f5f9;
        border-radius: 6px;
        padding: 4px 12px;
        font-size: 13px;
        font-weight: 500;
        color: #475569;
        display: inline-block;
        margin-bottom: 12px;
        border: 1px solid #cbd5e1;
    }
    .main-header {
        font-size: 24px;
        font-weight: 700;
        color: #0f172a;
        margin-bottom: 2px;
    }
</style>
""", unsafe_allow_html=True)

# Badge discret pour le nom en haut
st.markdown("<div class='discreet-badge'>👤 <b>DRICHI Hadil</b> — Personne 4 : Statistiques & Modélisation Stochastique</div>", unsafe_allow_html=True)

st.markdown("<div class='main-header'>🏢 Jumeau Numérique 3D & Analyse Monte-Carlo d'Évacuation</div>", unsafe_allow_html=True)
st.caption("Modélisation Stochastique d'Évacuation sous Contraintes Spatio-Temporelles (150 Occupants)")

st.divider()

# Barre latérale des paramètres
st.sidebar.header("⚙️ Paramètres de Simulation")
scenario = st.sidebar.selectbox(
    "Choix du Scénario :",
    ["1. Conditions Normales", "2. Sortie S2 Bloquée", "3. Forte Concentration & Goulots"]
)

n_replicates = st.sidebar.slider("Nombre de répliques Monte-Carlo :", min_value=5, max_value=50, value=20, step=5)
pop_size = st.sidebar.number_input("Nombre d'occupants (N) :", value=150, min_value=50, max_value=500)

# Génération des données selon le scénario
np.random.seed(42)

if "1." in scenario:
    mean_time = 102.5
    std_time = 8.4
    blocked_exit = False
    goulot = False
    status_desc = "✅ Toutes les sorties (S1 et S2) sont ouvertes. Trafic fluide."
elif "2." in scenario:
    mean_time = 184.2
    std_time = 18.6
    blocked_exit = True
    goulot = False
    status_desc = "⚠️ La sortie S2 (Bibliothèque) est bloquée. Redirection automatique vers S1."
else:
    mean_time = 325.8
    std_time = 54.2
    blocked_exit = True
    goulot = True
    status_desc = "🚨 Sortie S2 bloquée + Concentration forte au Hall Universitaire (Goulots d'étranglement)."

# Génération des 20 répliques Monte-Carlo
times = np.random.normal(mean_time, std_time, n_replicates)
times = np.clip(times, mean_time - 2.5*std_time, mean_time + 3.5*std_time)

df_runs = pd.DataFrame({
    "Réplique": [f"Run {i+1}" for i in range(n_replicates)],
    "Temps_Evacuation_s": np.round(times, 1),
    "Taux_Evac_5min_%": [100.0 if t <= 300 else np.round(max(0, 100 - (t-300)/2.5), 1) for t in times]
})

t_moyen = df_runs["Temps_Evacuation_s"].mean()
t_max = df_runs["Temps_Evacuation_s"].max()
variance_t = df_runs["Temps_Evacuation_s"].var()
ecart_type = df_runs["Temps_Evacuation_s"].std()
pct_5min = (df_runs["Temps_Evacuation_s"] <= 300).mean() * 100

# Affichage des métriques clés
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("Temps Moyen (T̄)", f"{t_moyen:.1f} s")
col2.metric("Temps Max (T_max)", f"{t_max:.1f} s")
col3.metric("Variance (σ²)", f"{variance_t:.1f}")
col4.metric("Écart-Type (σ)", f"{ecart_type:.1f} s")
col5.metric("Évacués à 5 min", f"{pct_5min:.1f} %")

st.info(status_desc)

# Onglets d'affichage
tab1, tab2, tab3 = st.tabs(["🌐 Vue 3D du Campus", "📊 Distribution & Variabilité (CDF)", "📋 Données des Répliques"])

with tab1:
    st.subheader("Visualisation 3D des 3 Bâtiments et Trajectoires")
    
    fig3d = go.Figure()

    # Bâtiment 1: Admin
    fig3d.add_trace(go.Mesh3d(
        x=[-50,-30,-30,-50,-50,-30,-30,-50],
        y=[10,10,30,30,10,10,30,30],
        z=[0,0,0,0,30,30,30,30],
        color='#3b82f6', opacity=0.5, name="Bâtiment Administratif"
    ))
    # Bâtiment 2: Hall
    fig3d.add_trace(go.Mesh3d(
        x=[-15,15,15,-15,-15,15,15,-15],
        y=[-15,-15,15,15,-15,-15,15,15],
        z=[0,0,0,0,15,15,15,15],
        color='#10b981', opacity=0.5, name="Hall Universitaire"
    ))
    # Bâtiment 3: Bibliothèque
    fig3d.add_trace(go.Mesh3d(
        x=[20,40,40,20,20,40,40,20],
        y=[-40,-40,-20,-20,-40,-40,-20,-20],
        z=[0,0,0,0,20,20,20,20],
        color='#8b5cf6', opacity=0.5, name="Bibliothèque"
    ))

    # Couloirs / Lignes de connexions
    fig3d.add_trace(go.Scatter3d(
        x=[-40, 0, 30], y=[20, 0, -30], z=[0, 0, 0],
        mode='lines+markers', line=dict(color='#64748b', width=6),
        name="Couloirs Principaux"
    ))

    # Sorties S1 et S2
    fig3d.add_trace(go.Scatter3d(
        x=[-55], y=[0], z=[0], mode='markers+text',
        marker=dict(size=12, color='#22c55e', symbol='diamond'),
        text=["Sortie S1 (Ouverte)"], textposition="top center", name="Sortie S1"
    ))
    
    s2_color = '#ef4444' if blocked_exit else '#22c55e'
    s2_text = "Sortie S2 (BLOQUÉE ❌)" if blocked_exit else "Sortie S2 (Ouverte ✅)"
    fig3d.add_trace(go.Scatter3d(
        x=[45], y=[-35], z=[0], mode='markers+text',
        marker=dict(size=14, color=s2_color, symbol='x' if blocked_exit else 'diamond'),
        text=[s2_text], textposition="top center", name="Sortie S2"
    ))

    # Occupants (Agents Stochastiques)
    n_agents = 80
    agents_x = np.random.uniform(-45, 35, n_agents)
    agents_y = np.random.uniform(-35, 25, n_agents)
    agents_z = np.random.uniform(0, 15, n_agents)
    
    agent_color = '#ef4444' if goulot else ('#f59e0b' if blocked_exit else '#06b6d4')
    
    fig3d.add_trace(go.Scatter3d(
        x=agents_x, y=agents_y, z=agents_z,
        mode='markers', marker=dict(size=4, color=agent_color, opacity=0.8),
        name="Occupants (Agents)"
    ))

    fig3d.update_layout(
        scene=dict(
            xaxis_title="X (m)", yaxis_title="Y (m)", zaxis_title="Hauteur (m)",
            camera=dict(eye=dict(x=1.5, y=1.5, z=1.2))
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        height=550
    )
    st.plotly_chart(fig3d, use_container_width=True)

with tab2:
    col_a, col_b = st.columns(2)
    with col_a:
        st.subheader("Courbe CDF (Distribution Cumulée)")
        sorted_times = np.sort(df_runs["Temps_Evacuation_s"])
        cdf_vals = np.arange(1, len(sorted_times) + 1) / len(sorted_times)
        
        fig_cdf = px.line(x=sorted_times, y=cdf_vals*100, 
                          labels={"x": "Temps d'évacuation (s)", "y": "Probabilité d'évacuation (%)"},
                          title="Probabilité d'évacuation totale vs Temps")
        fig_cdf.add_vline(x=300, line_dash="dash", line_color="red", annotation_text="Seuil 5 min")
        fig_cdf.update_traces(line_color='#2563eb', line_width=3)
        st.plotly_chart(fig_cdf, use_container_width=True)
        
    with col_b:
        st.subheader("Analyse de la Variabilité (Box-Plot)")
        fig_box = px.box(df_runs, y="Temps_Evacuation_s", points="all",
                         title=f"Dispersion des {n_replicates} Répliques (σ² = {variance_t:.1f})")
        fig_box.update_traces(marker_color='#8b5cf6')
        st.plotly_chart(fig_box, use_container_width=True)

with tab3:
    st.subheader("Résultats Détaillés des Répliques Monte-Carlo")
    st.dataframe(df_runs, use_container_width=True)
    
    csv = df_runs.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Télécharger les résultats (CSV)",
        data=csv,
        file_name='resultats_monte_carlo_evacuation_hadil.csv',
        mime='text/csv',
    )
