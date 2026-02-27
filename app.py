import streamlit as st

st.set_page_config(page_title="FutureCareer AI", page_icon="🤖")

st.title("🤖 FutureCareer AI")
st.subheader("Conseillère en emploi du futur")

# Base de données simple
data = {
    "Cybersécurité": {
        "jobs": ["Analyste SOC", "Pentester", "Cloud Security Engineer"],
        "skills": ["Réseau", "Linux", "Sécurité", "Cloud", "Python basique"]
    },
    "Data / IA": {
        "jobs": ["Data Analyst", "AI Specialist", "Machine Learning Technician"],
        "skills": ["Statistiques", "Python", "SQL", "Analyse de données"]
    },
    "Business": {
        "jobs": ["Chef de projet IA", "Consultant digital", "Product Manager"],
        "skills": ["Gestion", "Communication", "Analyse", "Outils numériques"]
    }
}

interest = st.selectbox("Ton domaine d’intérêt :", list(data.keys()))
level = st.selectbox("Ton niveau :", ["Débutant", "Intermédiaire", "Avancé"])
goal = st.selectbox("Ton objectif :", ["Trouver un emploi", "Stage", "Développer compétences"])

if st.button("Générer recommandations"):
    
    st.success("Résultats pour ton profil 👇")
    
    st.write("### Métiers du futur possibles :")
    for job in data[interest]["jobs"]:
        st.write("-", job)
    
    st.write("### Compétences à apprendre :")
    for skill in data[interest]["skills"]:
        st.write("-", skill)
    
    st.write("### Plan sur 30 jours :")
    st.write("""
    Semaine 1 : Apprendre les bases
    Semaine 2 : Mini-projet
    Semaine 3 : Portfolio + CV
    Semaine 4 : Postuler / Networking
    """)

st.divider()

st.write("### Chat (simulation IA)")

question = st.text_input("Pose une question :")

if question:
    if "futur" in question.lower():
        st.write("Les métiers liés à la technologie, la cybersécurité et la data seront très demandés.")
    elif "compétence" in question.lower():
        st.write("Les compétences importantes seront : pensée critique, technologie, communication et adaptation.")
    elif "remplacer" in question.lower():
        st.write("L’IA remplacera surtout les tâches répétitives, mais pas complètement les humains.")
    else:
        st.write("Bonne question ! L’IA va transformer les emplois plutôt que les supprimer.")