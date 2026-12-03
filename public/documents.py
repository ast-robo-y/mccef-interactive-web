import streamlit as st
from streamlit_pdf_viewer import pdf_viewer

st.title('Důležité dokumenty a Správa Fondu')

st.markdown("""
<div style="line-height: 1.55;">
    <p style="margin-bottom: 6px;">
        Ve druhé polovině roku 2026 prošel fond změnou správce.<br>
        <strong>Poděkování klientům:</strong> díky nim se Fondu MC Concordia podařilo získat 
        licenci na správu fondu, čímž nastala změna správce z 
        <em>Richfox Capital Investment Management B.V.</em> na <em>MC Concordia B.V.</em>
    </p>
    <span style="font-size: 0.82rem; color: #808495;">Prosinec 2026</span>
</div>
<hr style="margin: 10px 0 16px 0; border: none; border-top: 1px solid rgba(128, 132, 149, 0.25);">
""", unsafe_allow_html=True)

st.header("Aktuální dokumenty")
col_pdfs = st.columns([1, 3])
with col_pdfs[0]:
    option = st.selectbox(
            "Zvolte PDF k zobrazení a stažení.",
            ("Klíčový dokument (CZ)", "Key Information Document (ENG)", "Belangrijk document (NL)"),
        )
    if option == 'Klíčový dokument (CZ)':
        pdf = 'data/new_pdfs/20260819_KID_MC_Concordia_CZE.pdf'
        zoom = 1.15
    elif option == 'Key Information Document (ENG)':
        pdf = 'data/new_pdfs/20260819_KID_MC_Concordia_ENG.pdf'
        zoom = 1.15
    elif option == "Belangrijk document (NL)":
        pdf = 'data/new_pdfs/20260819_KID_MC_Concordia_NL.pdf'
        zoom = 1.15
    with open(pdf, "rb") as f:
        pdf_bytes = f.read()

    st.download_button(
        label="Stáhnout PDF",
        data=pdf_bytes,
        file_name= pdf.split('/')[-1],
        mime="application/pdf",
        icon = '📥'
    )
    st.markdown('<span style="font-size:9pt; color: grey;">Pro lepší zobrazení pdf souborů je lepší nejprve stáhnout zvolené pdf. Formuláře nejdou vyplňovat v ukázkové oblasti pdf ➡️.</span>', unsafe_allow_html=True)
with col_pdfs[1]:
    with st.container(border=True):    
        pdf_viewer(
            pdf,
            width=800,
            height=500,
            zoom_level=zoom,                    # 120% zoom
            viewer_align="center",             # Center alignment
            show_page_separator=True           # Show separators between pages
        )
    
st.divider()

st.header('Ostatní dokumenty (neaktuální)')
col_pdfs = st.columns([1, 3])
with col_pdfs[0]:
    option = st.selectbox(
            "Zvolte PDF k zobrazení a stažení.",
            ("Přehled", "Klíčové info", "Info Memorandum ENG", "Info Memorandum CZ", "Formulář subskripce", "Formulář certifikace"),
        )
    if option == 'Přehled':
        pdf = 'data/old_pdfs/Summary.pdf'
        zoom = 0.8
    elif option == 'Klíčové info':
        pdf = 'data/old_pdfs/Key_information_mccef.pdf'
        zoom = 1.15
    elif option == "Info Memorandum ENG":
        pdf = 'data/old_pdfs/Information_memorandum_2025_ENG.pdf'
        zoom = 1.15
    elif option == "Info Memorandum CZ":
        pdf = 'data/old_pdfs/Information_memorandum_2025_CZ.pdf'
        zoom = 1.15
    elif option == "Formulář subskripce":
        pdf = 'data/old_pdfs/Subscription_form.pdf'
        zoom = 1.15
    elif option == "Formulář certifikace":
        pdf = 'data/old_pdfs/Individual_self_certification_form.pdf'
        zoom = 1.15
    with open(pdf, "rb") as f:
        pdf_bytes = f.read()

    
    st.download_button(
        label="Stáhnout PDF",
        data=pdf_bytes,
        file_name= pdf.split('/')[-1],
        mime="application/pdf",
        icon = '📥'
    )
    st.markdown('<span style="font-size:9pt; color: grey;">Pro lepší zobrazení pdf souborů je lepší nejprve stáhnout zvolené pdf. Formuláře nejdou vyplňovat v ukázkové oblasti pdf ➡️.</span>', unsafe_allow_html=True)
with col_pdfs[1]:
    with st.container(border=True):    
        pdf_viewer(
            pdf,
            width=800,
            height=500,
            zoom_level=zoom,                    # 120% zoom
            viewer_align="center",             # Center alignment
            show_page_separator=True           # Show separators between pages
        )
    
