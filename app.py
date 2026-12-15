import re
import os
import datetime
import joblib
import pandas as pd
import streamlit as st

FICHIER_HISTO = "avis_enregistres.csv"
ORDRE = ["critique", "élevée", "faible", "aucune"]
COULEURS = {
    "critique": "#F96167",
    "élevée": "#1E2761",
    "faible": "#5B7DB1",
    "aucune": "#9CA3AF",
}

def nettoyer(texte):
    texte = re.sub(r"<br\s*/?>", " ", str(texte))
    return re.sub(r"\s+", " ", texte).strip()

@st.cache_resource
def charger_modele():
    return joblib.load("modele_urgence_v2.joblib")

def enregistrer(texte, niveau):
    ligne = pd.DataFrame([{
        "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
        "niveau": niveau,
        "texte": texte,
    }])
    entete = not os.path.exists(FICHIER_HISTO)
    ligne.to_csv(FICHIER_HISTO, mode="a", header=entete, index=False,
                 sep=";", encoding="utf-8-sig")

def lire_historique():
    if not os.path.exists(FICHIER_HISTO):
        return None
    df = pd.read_csv(FICHIER_HISTO, sep=";", encoding="utf-8-sig")
    df["niveau"] = pd.Categorical(df["niveau"], categories=ORDRE, ordered=True)
    return df.sort_values(["niveau", "date"], ascending=[True, False])

def colorer(valeur):
    couleur = COULEURS.get(valeur, "")
    return f"background-color: {couleur}; color: white; font-weight: bold" if couleur else ""

modele = charger_modele()

st.title("Détection du niveau d'urgence des avis")
st.write("Saisis un avis de restaurant. Le niveau est détecté et l'avis est enregistré avec sa couleur.")

avis = st.text_area("Avis", height=150, placeholder="Ex : Le poisson n'était pas frais, je suis malade.")

if st.button("Analyser et enregistrer"):
    if avis.strip():
        niveau = modele.predict([nettoyer(avis)])[0]
        enregistrer(avis.strip(), niveau)
        st.markdown(
            f'<div style="background:{COULEURS[niveau]};color:white;padding:12px;'
            f'border-radius:8px;font-size:20px;font-weight:bold">Niveau : {niveau}</div>',
            unsafe_allow_html=True,
        )
    else:
        st.warning("Saisis un avis avant d'analyser.")

st.divider()
st.subheader("Avis enregistrés")

historique = lire_historique()
if historique is None or historique.empty:
    st.info("Aucun avis enregistré pour l'instant.")
else:
    st.dataframe(
        historique.style.map(colorer, subset=["niveau"]),
        use_container_width=True,
        hide_index=True,
    )
    st.caption(f"{len(historique)} avis enregistrés dans {FICHIER_HISTO}")