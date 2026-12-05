import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# 1. Configuration de la page Streamlit (Thème Clair & Lumineux)
st.set_page_config(
    page_title="Simulation Évacuation 3D | DRICHI Hadil",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Design Custom Pro Clair (CSS Lumineux & Textes Lisibles)
st.markdown("""
<style>
    /* Fond principal blanc/gris très clair */
    .stApp {
        background-color: #F8FAFC;
        color: #0F172A;
    }
    
    /* Badge discret et petit pour Nom & Prénom */
    .student-badge {
        background-color: #EEF2FF;
        border: 1px solid #C7D2FE;
        padding: 4px 12px;
        border-radius: 16px;
        color: #4338CA;
        font-size: 0.82rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.5rem;
    }
    
    .main-title {
        color: #1E1B4B;
        font-size: 2.1rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        color: #475569;
        font-size: 0.98rem;
        margin-bottom: 1.5rem;
    }
    
    /* Cartes Métriques (KPIs) Claires */
    .metric-card {
        background-color: #FFFFFF;
        padding: 1.1rem;
        border-radius: 12px;
        border: 1px solid #E2E8F0;
        border-left: 5px solid #4F46E5;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    }
    .metric-value {
        font-size: 1.8rem;
        font-weight: 800;
        color: #1E1B4B;
    }
    .metric-label {
        font-size: 0.85rem;
        color: #64748B;
        font-weight: 600;
        text-transform: uppercase;
    }
</style>
""", unsafe_allow_html=True)

# 3. En-tête (Nom Petit & Élégant)
st.markdown("<div class='student-badge'>👤 DRICHI Hadil — Personne 4 (Modélisation Stochastique)</div>", unsafe_allow_html=True)
st.markdown("<div class='main-title'>🚨 Simulation Stochastique d'Évacuation d'Urgence</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Thématique 5 : Complexe de 3 Bâtiments (150 Personnes) & Modélisation 3D Monte-Carlo</div>", unsafe_allow_html=True)

# 4. Barre Latérale de Contrôle
st.sidebar.header("⚙️ Configuration des Scénarios")

scenario = st.sidebar.selectbox(
    "📌 Choisir le Scénario d'Évacuation",
    [
        "Scénario 1 : Conditions Normales (Toutes sorties S1, S2, S3 ouvertes)",
        "Scénario 2 : Sortie Principale S2 Bloquée (Dérivation de flux)",
        "Scénario 3 : Congestion Forte & Goulot d'Étranglement"
    ]
)

N_sims = st.sidebar.slider("🔄 Simulations Monte-Carlo (N)", min_value=5, max_value=50, value=20, step=5)
N_people = st.sidebar.slider("👥 Nombre d'Occupants (Bât. A, B, C)", min_value=50, max_value=300, value=150, step=10)
stoch_var = st.sidebar.slider("🎲 Variabilité Stochastique / Panique (σ)", min_value=10, max_value=80, value=30, step=5)

# 5. Calculs Stochastiques
np.random.seed(42)

if "Scénario 1" in scenario:
    mean_base = 178.5
    std_base = stoch_var * 0.75
    scen_color = "#10B981" # Vert
    status_s2 = "OUVERTE 🟢"
elif "Scénario 2" in scenario:
    mean_base = 265.9
    std_base = stoch_var * 1.35
    scen_color = "#F59E0B" # Orange
    status_s2 = "BLOQUÉE 🔴"
else:
    mean_base = 340.4
    std_base = stoch_var * 1.60
    scen_color = "#EF4444" # Rouge
    status_s2 = "CONGESTIONNÉE ⚠️"

times = np.random.normal(loc=mean_base, scale=std_base, size=N_sims)
times = np.clip(times, mean_base - 2.5*std_base, mean_base + 3*std_base)

mean_val = np.mean(times)
std_val = np.std(times, ddof=1)
max_val = np.max(times)
evac_5min = (np.sum(times <= 300) / N_sims) * 100

# 6. Affichage des KPIs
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
        <div class='metric-label'>✅ Évacués ≤ 5 min</div>
        <div class='metric-value'>{evac_5min:.0f} %</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# 7. Onglets Principaux
tab1, tab2, tab3 = st.tabs(["🏛️ Vue 3D du Campus & Flux", "📊 Distribution Stochastique & CDF", "📋 Tableau des 20 Simulations Monte-Carlo"])

with tab1:
    st.subheader("🌐 Jumeau Numérique 3D du Complexe de 3 Bâtiments")
    
    # Construction du Graphe 3D Interactif avec Plotly
    fig3d = go.Figure()
    
    def create_building_mesh(x0, y0, z0, dx, dy, dz, name, color):
        # 8 Sommets du pavé 3D
        x = [x0, x0+dx, x0+dx, x0, x0, x0+dx, x0+dx, x0]
        y = [y0, y0, y0+dy, y0+dy, y0, y0, y0+dy, y0+dy]
        z = [z0, z0, z0, z0, z0+dz, z0+dz, z0+dz, z0+dz]
        
        # Triangles formant les 6 faces
        i = [7, 0, 0, 0, 4, 4, 6, 6, 4, 0, 3, 2]
        j = [4, 5, 1, 2, 5, 6, 5, 2, 0, 1, 6, 3]
        k = [0, 1, 2, 3, 6, 7, 1, 1, 7, 5, 7, 7]
        
        return go.Mesh3d(
            x=x, y=y, z=z, i=i, j=j, k=k,
            color=color, opacity=0.8, name=name,
            showscale=False
        )

    # 1. Bâtiment A (Administratif - Bleu)
    fig3d.add_trace(create_building_mesh(0, 0, 0, 30, 20, 15, "Bâtiment A (Administratif)", "#3B82F6"))
    # 2. Bâtiment B (Hall Universitaire - Violet)
    fig3d.add_trace(create_building_mesh(45, 0, 0, 35, 25, 20, "Bâtiment B (Hall)", "#8B5CF6"))
    # 3. Bâtiment C (Bibliothèque - Vert)
    fig3d.add_trace(create_building_mesh(20, 35, 0, 25, 20, 12, "Bâtiment C (Bibliothèque)", "#10B981"))
    
    # Trajectoires / Flux des personnes
    np.random.seed(10)
    # Personnes dans Bat A -> Sortie S1
    pa_x = np.random.uniform(5, 25, int(N_people*0.4))
    pa_y = np.random.uniform(5, 15, int(N_people*0.4))
    pa_z = np.random.uniform(1, 12, int(N_people*0.4))
    fig3d.add_trace(go.Scatter3d(x=pa_x, y=pa_y, z=pa_z, mode='markers', marker=dict(size=3, color='#2563EB'), name='Occupants Bât. A'))

    # Personnes dans Bat B -> Sortie S2
    pb_x = np.random.uniform(50, 75, int(N_people*0.35))
    pb_y = np.random.uniform(5, 20, int(N_people*0.35))
    pb_z = np.random.uniform(1, 15, int(N_people*0.35))
    fig3d.add_trace(go.Scatter3d(x=pb_x, y=pb_y, z=pb_z, mode='markers', marker=dict(size=3, color='#7C3AED'), name='Occupants Bât. B'))

    # Sorties d'urgence (Points S1, S2, S3)
    fig3d.add_trace(go.Scatter3d(x=[30], y=[10], z=[0], mode='markers+text', marker=dict(size=8, color='green'), text=["Sortie S1"], textposition="top center", name="Sortie S1 (Est)"))
    
    if "Scénario 2" in scenario:
        # S2 Bloquée en Rouge
        fig3d.add_trace(go.Scatter3d(x=[45], y=[10], z=[0], mode='markers+text', marker=dict(size=12, color='red', symbol='x'), text=["⚠️ S2 BLOQUÉE"], textposition="top center", name="Sortie S2 (Bloquée)"))
        # Flèche de dérivation vers S1
        fig3d.add_trace(go.Scatter3d(x=[45, 30], y=[10, 10], z=[1, 1], mode='lines', line=dict(color='orange', width=6, dash='dash'), name="Dérivation de flux"))
    else:
        fig3d.add_trace(go.Scatter3d(x=[45], y=[10], z=[0], mode='markers+text', marker=dict(size=8, color='green'), text=["Sortie S2"], textposition="top center", name="Sortie S2 (Sud)"))

    if "Scénario 3" in scenario:
        # Zone d'embouteillage au couloir
        cx = np.random.uniform(28, 32, 40)
        cy = np.random.uniform(8, 12, 40)
        cz = np.random.uniform(0, 2, 40)
        fig3d.add_trace(go.Scatter3d(x=cx, y=cy, z=cz, mode='markers', marker=dict(size=5, color='red'), name="Congestion / Bottleneck"))

    fig3d.update_layout(
        scene=dict(
            xaxis_title='X (Mètres)',
            yaxis_title='Y (Mètres)',
            zaxis_title='Z (Hauteur)',
            camera=dict(eye=dict(x=1.5, y=-1.5, z=1.2))
        ),
        margin=dict(l=0, r=0, b=0, t=30),
        template="plotly_white",
        height=550
    )
    
    st.plotly_chart(fig3d, use_container_width=True)

with tab2:
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        st.subheader("📈 Distribution Monte-Carlo des Temps")
        df_times = pd.DataFrame({"Temps (s)": times})
        fig_hist = px.histogram(df_times, x="Temps (s)", nbins=10, marginal="box", color_discrete_sequence=[scen_color], title=f"Histogramme des {N_sims} Simulations")
        fig_hist.add_vline(x=mean_val, line_dash="dash", line_color="red", annotation_text=f"Moyenne = {mean_val:.1f}s")
        fig_hist.add_vline(x=300, line_dash="dot", line_color="orange", annotation_text="Seuil 5 min")
        fig_hist.update_layout(template="plotly_white")
        st.plotly_chart(fig_hist, use_container_width=True)
        
    with col_g2:
        st.subheader("📉 Fonction de Distribution Taux (CDF)")
        sorted_t = np.sort(times)
        cdf = np.arange(1, len(sorted_t) + 1) / len(sorted_t)
        df_cdf = pd.DataFrame({"Temps (s)": sorted_t, "Probabilité Cumulée F(t)": cdf})
        fig_cdf = px.line(df_cdf, x="Temps (s)", y="Probabilité Cumulée F(t)", title="Courbe CDF : Probabilité d'Évacuation Totale", color_discrete_sequence=["#4F46E5"])
        fig_cdf.add_hline(y=0.95, line_dash="dash", line_color="green", annotation_text="95% Évacués")
        fig_cdf.update_layout(template="plotly_white")
        st.plotly_chart(fig_cdf, use_container_width=True)

with tab3:
    st.subheader(f"📋 Détail des {N_sims} Répliques Monte-Carlo")
    
    df_sims = pd.DataFrame({
        "N° Simulation": [f"Sim #{i+1:02d}" for i in range(N_sims)],
        "Temps d'Évacuation (s)": np.round(times, 2),
        "Temps d'Évacuation (min)": np.round(times / 60, 2),
        "Respect Seuil 5 min": ["✅ Oui" if t <= 300 else "❌ Non (Retard)" for t in times],
        "Statut Issue S2": [status_s2] * N_sims
    })
    
    st.dataframe(df_sims, use_container_width=True, hide_index=True)
    
    # Export CSV
    csv_data = df_sims.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Télécharger les Résultats en CSV", data=csv_data, file_name="simulation_monte_carlo_evacuation.csv", mime="text/csv")

st.caption("Projet Modélisation & Simulation de Systèmes Stochastiques — DRICHI Hadil")
