import streamlit as st

# ===== EN-TÊTE =====
with st.sidebar:
   st.title("Mouhamed Kounta")
   st.subheader("Spécialiste en Géomatique & SIG")
   st.write("Dakar/Sénégal | 📧 mkounta0410@email.com | 📞 +221 78 609 19 44")

st.divider()

# ===== PROFIL =====
st.header("👤 Profil")
st.write("""
Spécialiste en géomatique et systèmes d’information géographique (SIG),
avec une expérience en levés topographiques, analyse spatiale
et cartographie numérique.
""")

# ===== COMPÉTENCES =====
st.header(" Compétences")
competences = [
    "SIG : QGIS, ArcGIS",
    "Topographie & Levés terrain",
    "Python",
    "Streamlit",
    "AutoCAD"
]
st.markdown("- " + "\n- ".join(competences))

# ===== EXPÉRIENCE =====
st.header("💼 Expérience ")
st.markdown("""
- Traitement et analyse de données spatiales  
- Production de cartes thématiques  
- Collecte de données terrain  
""")

# ===== FORMATION =====
st.header("🎓 Formation")
st.write("**Brevet de thecnicien supperieur en geomatique**")
st.write("**licence geographie en cour**")
st.write("**Bacaloreat**")




