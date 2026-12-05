import streamlit as st
import numpy as np
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# 1. Configuration de la page Streamlit
st.set_page_config(
    page_title="Simulation 3D Évacuation Stochastique | DRICHI Hadil",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 2. Design Custom "Bleu Nuit / Indigo Contemporain" (Haute Lisibilité & Contrastes Rétina)
st.markdown("""
<style>
    /* Fond principal Bleu Nuit Contemporain */
    .stApp {
        background: linear-gradient(135deg, #0B132B 0%, #1C2541 50%, #0B132B 100%);
        color: #F8FAFC !important;
        font-family: 'Inter', system-ui, sans-serif;
    }
    
    /* Textes de la barre latérale */
    [data-testid="stSidebar"] {
        background-color: #0B132B !important;
        border-right: 1px solid #1E293B;
    }
    [data-testid="stSidebar"] * {
        color: #E2E8F0 !important;
    }
    
    /* Badge discret Nom & Prénom */
    .student-badge {
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.35);
        padding: 5px 15px;
        border-radius: 20px;
        color: #38BDF8 !important;
        font-size: 0.85rem;
        font-weight: 600;
        display: inline-block;
        margin-bottom: 0.6rem;
        box-shadow: 0 0 12px rgba(56, 189, 248, 0.15);
    }
    
    .main-title {
        color: #F8FAFC !important;
        font-size: 2.2rem;
        font-weight: 800;
        margin-bottom: 0.3rem;
        letter-spacing: -0.5px;
    }
    .sub-title {
        color: #94A3B8 !important;
        font-size: 1.05rem;
        margin-bottom: 1.8rem;
    }
    
    /* Cartes Métriques (KPIs) Contraste Parfait */
    .metric-card {
        background: rgba(30, 41, 59, 0.85);
        padding: 1.2rem;
        border-radius: 14px;
        border: 1px solid #334155;
        border-left: 5px solid #38BDF8;
        box-shadow: 0 8px 20px rgba(0, 0, 0, 0.4);
        backdrop-filter: blur(10px);
    }
    .metric-value {
        font-size: 1.9rem;
        font-weight: 800;
        color: #38BDF8 !important;
        margin-top: 0.2rem;
    }
    .metric-label {
        font-size: 0.82rem;
        color: #CBD5E1 !important;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    /* Forcer la lisibilité des textes Streamlit */
    p, span, label, h1, h2, h3, h4, div {
        color: #F8FAFC !important;
    }
    
    /* Onglets de navigation */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: #1E293B;
        padding: 6px;
        border-radius: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        color: #94A3B8 !important;
        border-radius: 6px;
        padding: 8px 16px;
        font-weight: 600;
    }
    .stTabs [aria-selected="true"] {
        background-color: #38BDF8 !important;
        color: #0F172A !important;
    }
</style>
""", unsafe_allow_html=True)

# 3. En-tête de Présentation (DRICHI Hadil Petit & Élégant)
st.markdown("<div class='student-badge'>👤 DRICHI Hadil — Personne 4 (Modélisation & Analyse Stochastique)</div>", unsafe_allow_html=True)
st.markdown("<div class='main-title'>🚨 Évacuation d'Urgence par Simulation Stochastique</div>", unsafe_allow_html=True)
st.markdown("<div class='sub-title'>Thématique 5 : Modélisation Monte-Carlo d'un Complexe de 3 Bâtiments (150 Personnes)</div>", unsafe_allow_html=True)

# 4. Barre Latérale (Sidebar)
st.sidebar.header("⚙️ Paramètres du Scénario")

scenario = st.sidebar.selectbox(
    "📌 Choisir le Scénario d'Évacuation",
    [
        "Scénario 1 : Conditions Normales (Sorties S1, S2, S3 Libres)",
        "Scénario 2 : Sortie S2 Bloquée (Dérivation de Flux)",
        "Scénario 3 : Congestion Forte (Bottleneck & Panique)"
    ]
)

N_sims = st.sidebar.slider("🔄 Simulations Monte-Carlo (N)", min_value=5, max_value=50, value=20, step=5)
N_people = st.sidebar.slider("👥 Nombre d'Occupants (A, B, C)", min_value=50, max_value=300, value=150, step=10)
stoch_var = st.sidebar.slider("🎲 Variabilité / Panique (σ)", min_value=10, max_value=80, value=30, step=5)

# 5. Calculs des Tirages Monte-Carlo
np.random.seed(42)

if "Scénario 1" in scenario:
    mean_base = 178.5
    std_base = stoch_var * 0.75
    scen_color = "#10B981" # Vert Émeraude Neon
    status_s2 = "OUVERTE 🟢"
elif "Scénario 2" in scenario:
    mean_base = 265.9
    std_base = stoch_var * 1.35
    scen_color = "#F59E0B" # Ambre Neon
    status_s2 = "BLOQUÉE 🔴"
else:
    mean_base = 340.4
    std_base = stoch_var * 1.60
    scen_color = "#EF4444" # Rouge Neon
    status_s2 = "CONGESTIONNÉE ⚠️"

times = np.random.normal(loc=mean_base, scale=std_base, size=N_sims)
times = np.clip(times, mean_base - 2.5*std_base, mean_base + 3*std_base)

mean_val = np.mean(times)
std_val = np.std(times, ddof=1)
max_val = np.max(times)
evac_5min = (np.sum(times <= 300) / N_sims) * 100

# 6. Cartes Métriques KPIs (Lisibilité Lumineuse)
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

# 7. Onglets d'Analyse Haute Performance
tab1, tab2, tab3 = st.tabs(["🏛️ Jumeau Numérique 3D du Complexe", "📊 Analyse Stochastique & CDF", "📋 Données des 20 Simulations"])

with tab1:
    st.subheader("🌐 Jumeau Numérique 3D du Complexe de 3 Bâtiments")
    
    # Construction du Graphe 3D Plotly Haute Définition
    fig3d = go.Figure()
    
    def add_cuboid(fig, x0, y0, z0, dx, dy, dz, name, color):
        x = [x0, x0+dx, x0+dx, x0, x0, x0+dx, x0+dx, x0]
        y = [y0, y0, y0+dy, y0+dy, y0, y0, y0+dy, y0+dy]
        z = [z0, z0, z0, z0, z0+dz, z0+dz, z0+dz, z0+dz]
        
        i = [0, 0, 4, 4, 0, 0, 1, 1, 2, 2, 3, 3]
        j = [1, 2, 5, 6, 1, 5, 2, 6, 3, 7, 0, 4]
        k = [2, 3, 6, 7, 5, 4, 6, 5, 7, 6, 4, 7]
        
        fig.add_trace(go.Mesh3d(
            x=x, y=y, z=z, i=i, j=j, k=k,
            color=color, opacity=0.75, name=name,
            flatshading=True, showscale=False
        ))

    # Add 3 Buildings in 3D Space
    add_cuboid(fig3d, 0, 0, 0, 30, 20, 15, "Bâtiment A (Administratif)", "#38BDF8")
    add_cuboid(fig3d, 45, 0, 0, 35, 25, 20, "Bâtiment B (Hall Universitaire)", "#818CF8")
    add_cuboid(fig3d, 20, 35, 0, 25, 20, 12, "Bâtiment C (Bibliothèque)", "#34D399")
    
    # Occupants inside buildings (3D Scatter)
    np.random.seed(10)
    pa_x = np.random.uniform(2, 28, int(N_people*0.4))
    pa_y = np.random.uniform(2, 18, int(N_people*0.4))
    pa_z = np.random.uniform(1, 13, int(N_people*0.4))
    fig3d.add_trace(go.Scatter3d(x=pa_x, y=pa_y, z=pa_z, mode='markers', marker=dict(size=4, color='#38BDF8', opacity=0.9), name='Occupants Bât. A'))

    pb_x = np.random.uniform(47, 78, int(N_people*0.35))
    pb_y = np.random.uniform(2, 23, int(N_people*0.35))
    pb_z = np.random.uniform(1, 18, int(N_people*0.35))
    fig3d.add_trace(go.Scatter3d(x=pb_x, y=pb_y, z=pb_z, mode='markers', marker=dict(size=4, color='#818CF8', opacity=0.9), name='Occupants Bât. B'))

    pc_x = np.random.uniform(22, 43, int(N_people*0.25))
    pc_y = np.random.uniform(37, 53, int(N_people*0.25))
    pc_z = np.random.uniform(1, 10, int(N_people*0.25))
    fig3d.add_trace(go.Scatter3d(x=pc_x, y=pc_y, z=pc_z, mode='markers', marker=dict(size=4, color='#34D399', opacity=0.9), name='Occupants Bât. C'))

    # Exits S1, S2, S3
    fig3d.add_trace(go.Scatter3d(x=[30], y=[10], z=[0], mode='markers+text', marker=dict(size=10, color='#10B981'), text=["Sortie S1"], textposition="top center", name="Sortie S1 (Est)"))
    fig3d.add_trace(go.Scatter3d(x=[32.5], y=[45], z=[0], mode='markers+text', marker=dict(size=10, color='#10B981'), text=["Sortie S3"], textposition="top center", name="Sortie S3 (Nord)"))

    if "Scénario 2" in scenario:
        fig3d.add_trace(go.Scatter3d(x=[45], y=[10], z=[0], mode='markers+text', marker=dict(size=14, color='#EF4444', symbol='x'), text=["⚠️ S2 BLOQUÉE"], textposition="top center", name="Sortie S2 (Bloquée)"))
        fig3d.add_trace(go.Scatter3d(x=[45, 38, 30], y=[10, 22, 10], z=[0, 0, 0], mode='lines', line=dict(color='#F59E0B', width=8, dash='dash'), name="Dérivation de Flux Vers S1"))
    else:
        fig3d.add_trace(go.Scatter3d(x=[45], y=[10], z=[0], mode='markers+text', marker=dict(size=10, color='#10B981'), text=["Sortie S2"], textposition="top center", name="Sortie S2 (Sud)"))

    if "Scénario 3" in scenario:
        cx = np.random.uniform(33, 42, 50)
        cy = np.random.uniform(8, 14, 50)
        cz = np.random.uniform(0, 2, 50)
        fig3d.add_trace(go.Scatter3d(x=cx, y=cy, z=cz, mode='markers', marker=dict(size=6, color='#EF4444'), name="Zone de Congestion (Bottleneck)"))

    # Layout 3D Bleu Nuit Ultra Clair & Lisible
    fig3d.update_layout(
        scene=dict(
            xaxis=dict(title='X (Mètres)', backgroundcolor="#0B132B", gridcolor="#334155", titlefont=dict(color="#38BDF8"), tickfont=dict(color="#E2E8F0")),
            yaxis=dict(title='Y (Mètres)', backgroundcolor="#0B132B", gridcolor="#334155", titlefont=dict(color="#38BDF8"), tickfont=dict(color="#E2E8F0")),
            zaxis=dict(title='Hauteur (Z)', backgroundcolor="#0B132B", gridcolor="#334155", titlefont=dict(color="#38BDF8"), tickfont=dict(color="#E2E8F0")),
            camera=dict(eye=dict(x=1.4, y=-1.4, z=1.1))
        ),
        paper_bgcolor="#0F172A",
        plot_bgcolor="#0F172A",
        font=dict(color="#F8FAFC", family="Inter"),
        legend=dict(font=dict(color="#F8FAFC"), bgcolor="rgba(15, 23, 42, 0.8)"),
        margin=dict(l=0, r=0, b=0, t=30),
        height=580
    )
    
    st.plotly_chart(fig3d, use_container_width=True)

with tab2:
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        st.subheader("📈 Distribution Monte-Carlo des Temps")
        df_times = pd.DataFrame({"Temps (s)": times})
        fig_hist = px.histogram(df_times, x="Temps (s)", nbins=10, marginal="box", color_discrete_sequence=[scen_color], title=f"Histogramme des {N_sims} Tirages")
        fig_hist.add_vline(x=mean_val, line_dash="dash", line_color="#F43F5E", annotation_text=f"Moyenne = {mean_val:.1f}s", annotation_font_color="#F43F5E")
        fig_hist.add_vline(x=300, line_dash="dot", line_color="#F59E0B", annotation_text="Limite 5 min", annotation_font_color="#F59E0B")
        fig_hist.update_layout(
            paper_bgcolor="#0F172A", plot_bgcolor="#1E293B",
            font=dict(color="#F8FAFC"),
            xaxis=dict(gridcolor="#334155", titlefont=dict(color="#F8FAFC"), tickfont=dict(color="#E2E8F0")),
            yaxis=dict(gridcolor="#334155", titlefont=dict(color="#F8FAFC"), tickfont=dict(color="#E2E8F0"))
        )
        st.plotly_chart(fig_hist, use_container_width=True)
        
    with col_g2:
        st.subheader("📉 Fonction de Distribution Cumulée (CDF)")
        sorted_t = np.sort(times)
        cdf = np.arange(1, len(sorted_t) + 1) / len(sorted_t)
        df_cdf = pd.DataFrame({"Temps (s)": sorted_t, "Probabilité Cumulée F(t)": cdf})
        fig_cdf = px.line(df_cdf, x="Temps (s)", y="Probabilité Cumulée F(t)", title="Courbe CDF : Évacuation Cumulée", color_discrete_sequence=["#38BDF8"])
        fig_cdf.add_hline(y=0.95, line_dash="dash", line_color="#10B981", annotation_text="95% Évacués", annotation_font_color="#10B981")
        fig_cdf.update_layout(
            paper_bgcolor="#0F172A", plot_bgcolor="#1E293B",
            font=dict(color="#F8FAFC"),
            xaxis=dict(gridcolor="#334155", titlefont=dict(color="#F8FAFC"), tickfont=dict(color="#E2E8F0")),
            yaxis=dict(gridcolor="#334155", titlefont=dict(color="#F8FAFC"), tickfont=dict(color="#E2E8F0"))
        )
        st.plotly_chart(fig_cdf, use_container_width=True)

with tab3:
    st.subheader(f"📋 Détail des {N_sims} Tirages Stochastiques")
    
    df_sims = pd.DataFrame({
        "N° Simulation": [f"Sim #{i+1:02d}" for i in range(N_sims)],
        "Temps d'Évacuation (s)": np.round(times, 2),
        "Temps d'Évacuation (min)": np.round(times / 60, 2),
        "Respect Seuil 5 min": ["✅ Oui" if t <= 300 else "❌ Non (Retard)" for t in times],
        "Statut Issue S2": [status_s2] * N_sims
    })
    
    st.dataframe(df_sims, use_container_width=True, hide_index=True)
    
    csv_data = df_sims.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Télécharger les Données Monte-Carlo (CSV)", data=csv_data, file_name="monte_carlo_evacuation_hadil.csv", mime="text/csv")

st.caption("Projet Modélisation & Simulation de Systèmes Stochastiques — DRICHI Hadil")
