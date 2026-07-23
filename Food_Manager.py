import os
import sys
import importlib.metadata

# --- FIX METADATI STREAMLIT PER L'ESEGUIBILE ---
try:
    importlib.metadata.version("streamlit")
except importlib.metadata.PackageNotFoundError:
    from types import ModuleType
    meta = ModuleType("streamlit.version")
    meta.__version__ = "1.35.0"
    sys.modules["streamlit.version"] = meta
# ---------------------------------------------

import streamlit.web.cli as stcli
import streamlit as st
import pandas as pd
import json
import base64
from io import BytesIO
from PIL import Image
# --- LOGO (Definito una volta sola) ---
LOGO_CUOCOGRAFO = """data:image/png;base64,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Y0hSTQAAeiYAAICEAAD6AAAAgOgAAHUwAADqYAAAOpgAABdwnLpRPAAAAAlwSFlzAAALEwAACxMBAJqcGAAABO5pVFh0WE1MOmNvbS5hZG9iZS54bXAAAAAAADw/eHBhY2tldCBiZWdpbj0i77u/IiBpZD0iVzVNME1wQ2VoaUh6cmVTek5UY3prYzlkIj8+IDx4OnhtcG1ldGEgeG1sbnM6eD0iYWRvYmU6bnM6bWV0YS8iIHg6eG1wdGs9IkFkb2JlIFhNUCBDb3JlIDkuMS1jMDAyIDc5LmExY2QxMmYsIDIwMjQvMTEvMTEtMTk6MDg6NDYgICAgICAgICI+IDxyZGY6UkRGIHhtbG5zOnJkZj0iaHR0cDovL3d3dy53My5vcmcvMTk5OS8wMi8yMi1yZGYtc3ludGF4LW5zIyI+IDxyZGY6RGVzY3JpcHRpb24gcmRmOmFib3V0PSIiIHhtbG5zOnhtcD0iaHR0cDovL25zLmFkb2JlLmNvbS94YXAvMS4wLyIgeG1sbnM6ZGM9Imh0dHA6Ly9wdXJsLm9yZy9kYy9lbGVtZW50cy8xLjEvIiB4bWxuczp4bXBNTT0iaHR0cDovL25zLmFkb2JlLmNvbS94YXAvMS4wL21tLyIgeG1sbnM6c3RFdnQ9Imh0dHA6Ly9ucy5hZG9iZS5jb20veGFwLzEuMC9zVHlwZS9SZXNvdXJjZUV2ZW50IyIgeG1sbnM6cGhvdG9zaG9wPSJodHRwOi8vbnMuYWRvYmUuY29tL3Bob3Rvc2hvcC8xLjAvIiB4bXA6Q3JlYXRvclRvb2w9IkFkb2JlIFBob3Rvc2hvcCAyNi40IChXaW5kb3dzKSIgeG1wOkNyZWF0ZURhdGU9IjIwMjYtMDctMTdUMjM6NDI6NTIrMDI6MDAiIHhtcDpNZXRhZGF0YURhdGU9IjIwMjYtMDctMTdUMjM6NDI6NTIrMDI6MDAiIHhtcDpNb2RpZnlEYXRlPSIyMDI2LTA3LTE3VDIzOjQyOjUyKzAyOjAwIiBkYzpmb3JtYXQ9ImltYWdlL3BuZyIgeG1wTU06SW5zdGFuY2VJRD0ieG1wLmlpZDo3ODBmZjdjNS0xMmNiLTJmNDItYjA4Yy0wMzUxYTlkZGMxZWYiIHhtcE1NOkRvY3VtZW50SUQ9InhtcC5kaWQ6NzgwZmY3YzUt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"""

# --- CONFIGURAZIONE PAGINA ---
st.set_page_config(page_title="Food-Manager", page_icon="⚖️", layout="wide")
st.title("⚖️ Food-Manager - Food Cost & Gestione Ricette")
# --- INIZIALIZZAZIONE STATO ---
if 'listino' not in st.session_state:
    st.session_state.listino = {}
if 'ricettario' not in st.session_state:
    st.session_state.ricettario = {}
if 'ricetta_corrente' not in st.session_state:
    st.session_state.ricetta_corrente = {}
if 'nome_corrente' not in st.session_state:
    st.session_state.nome_corrente = "Nuova Ricetta"
if 'cat_corrente' not in st.session_state:
    st.session_state.cat_corrente = "Dolce"
if 'porzioni_correnti' not in st.session_state:
    st.session_state.porzioni_correnti = 1

# --- FUNZIONI DI CALCOLO ---
def calcola_costo_reale(prezzo_lordo, scarto_perc, qta_netta, unita):
    if unita.lower() in ['kg', 'lt', 'litro', 'l']:
        qta_calcolo = qta_netta / 1000.0
    else:
        qta_calcolo = qta_netta 
        
    scarto = min(scarto_perc, 99.99) 
    prezzo_reale_unita = prezzo_lordo / (1 - (scarto / 100.0))
    costo_totale = prezzo_reale_unita * qta_calcolo
    return round(costo_totale, 3)

# --- CREAZIONE DELLE TRE SCHEDE ---
tab1, tab2, tab3 = st.tabs(["🛒 1. Il Listino", "⚖️ 2. La Fucina (Ricettario)", "📊 3. L'Analisi (Margini)"])

# ==========================================
# TAB 1: IL LISTINO
# ==========================================
with tab1:
    st.header("Gestione Ingredienti")
    
    col_salva1, col_salva2 = st.columns([1, 1])
    with col_salva1:
        if st.session_state.listino:
            listino_ordinato = dict(sorted(st.session_state.listino.items()))
            json_listino = json.dumps(listino_ordinato, indent=4)
            st.download_button(
                label="💾 Salva Listino Master (JSON)",
                data=json_listino,
                file_name="foodmgr_listino.json",
                mime="application/json",
                type="primary"
            )
    with col_salva2:
        file_listino = st.file_uploader("📂 Carica Listino (JSON)", type=["json"])
        if file_listino is not None:
            try:
                st.session_state.listino = json.load(file_listino)
                st.success("Listino caricato correttamente!")
            except:
                st.error("Errore nella lettura del file.")

    st.markdown("---")
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.subheader("Aggiungi Singolo Ingrediente")
        with st.form("form_ingrediente", clear_on_submit=True):
            nome_ing = st.text_input("Nome Ingrediente")
            prezzo_ing = st.number_input("Prezzo d'acquisto (Ivato)", min_value=0.0, step=0.01, format="%.2f")
            unita_ing = st.selectbox("Unità di Misura", ["kg", "pz", "lt", "l"])
            scarto_ing = st.number_input("% Scarto Standard", min_value=0.0, max_value=99.0, value=0.0, step=1.0)
            
            if st.form_submit_button("Aggiungi al Listino"):
                if nome_ing:
                    st.session_state.listino[nome_ing] = {
                        "Prezzo": prezzo_ing,
                        "Unita": unita_ing,
                        "Scarto": scarto_ing
                    }
                    st.success(f"{nome_ing} aggiunto!")
    
    with col2:
        st.subheader("Importazione Rapida (Testo)")
        testo_import = st.text_area("Copia/Incolla la lista: Nome | Prezzo | Unità | Scarto")
        if st.button("Importa Lista Testuale"):
            righe = testo_import.strip().split('\n')
            for riga in righe:
                if '|' in riga:
                    parti = [p.strip() for p in riga.split('|')]
                    if len(parti) >= 4:
                        n = parti[0]
                        p = float(parti[1].replace(',', '.'))
                        u = parti[2].lower()
                        s = float(parti[3].replace(',', '.'))
                        st.session_state.listino[n] = {"Prezzo": p, "Unita": u, "Scarto": s}
            st.success("Lista importata con successo!")

    if st.session_state.listino:
        st.markdown("---")
        st.subheader("Il tuo Listino (Clicca sulle celle per modificarle!)")
        df_listino = pd.DataFrame.from_dict(st.session_state.listino, orient='index').sort_index()
        # AGGIORNATO: width='stretch' invece di use_container_width=True
        df_modificato = st.data_editor(df_listino, width='stretch', key="editor_listino")
        st.session_state.listino = df_modificato.to_dict(orient='index')

# ==========================================
# TAB 2: LA FUCINA (RICETTARIO)
# ==========================================
with tab2:
    st.header("🗂️ Archivio Ricettario")
    col_ric1, col_ric2 = st.columns(2)
    with col_ric1:
        if st.session_state.ricettario:
            ricettario_ordinato = dict(sorted(st.session_state.ricettario.items()))
            json_ricettario = json.dumps(ricettario_ordinato, indent=4)
            st.download_button(
                label="💾 Scarica Ricettario Master (JSON)",
                data=json_ricettario,
                file_name="foodmgr_ricettario.json",
                mime="application/json",
                type="primary"
            )
    with col_ric2:
        file_ricettario = st.file_uploader("📂 Carica Ricettario Master (JSON)", type=["json"], key="up_ric")
        if file_ricettario is not None:
            try:
                st.session_state.ricettario = json.load(file_ricettario)
                st.success("Ricettario Master caricato!")
            except:
                st.error("Errore nel caricamento del Ricettario.")

    st.markdown("---")
    st.header("🛠️ La Fucina (Composizione)")
    
    col_sel1, col_sel2 = st.columns([2, 1])
    with col_sel1:
        lista_ricette_ordinate = sorted(list(st.session_state.ricettario.keys()))
        opzioni_ricette = ["+ Crea Nuova Ricetta"] + lista_ricette_ordinate
        scelta_ricetta = st.selectbox("Seleziona dal Ricettario:", opzioni_ricette)
    with col_sel2:
        st.write("")
        st.write("")
        if st.button("Carica in Fucina per Modifica"):
            if scelta_ricetta == "+ Crea Nuova Ricetta":
                st.session_state.nome_corrente = ""
                st.session_state.cat_corrente = "Dolce"
                st.session_state.porzioni_correnti = 1
                st.session_state.ricetta_corrente = {}
            else:
                dati = st.session_state.ricettario[scelta_ricetta]
                st.session_state.nome_corrente = scelta_ricetta
                st.session_state.cat_corrente = dati.get("Categoria", "Dolce")
                st.session_state.porzioni_correnti = dati.get("Porzioni", 1)
                st.session_state.ricetta_corrente = dati.get("Ingredienti", {})
            st.rerun()

    col_titolo1, col_titolo2, col_titolo3 = st.columns([2, 1, 1])
    with col_titolo1:
        st.session_state.nome_corrente = st.text_input("Nome Preparazione:", value=st.session_state.nome_corrente)
    with col_titolo2:
        categorie = ["Antipasto", "Primo", "Secondo", "Contorno", "Dolce", "Base/Mix"]
        try:
            idx = categorie.index(st.session_state.cat_corrente)
        except ValueError:
            idx = 4
        st.session_state.cat_corrente = st.selectbox("Categoria:", categorie, index=idx)
    with col_titolo3:
        st.session_state.porzioni_correnti = st.number_input("Porzioni:", min_value=1, value=st.session_state.porzioni_correnti, step=1)

    if st.button("✅ Salva le modifiche nel Ricettario Interno"):
        if st.session_state.nome_corrente.strip() == "":
            st.warning("Inserisci un nome per la ricetta!")
        else:
            st.session_state.ricettario[st.session_state.nome_corrente] = {
                "Categoria": st.session_state.cat_corrente,
                "Porzioni": st.session_state.porzioni_correnti,
                "Ingredienti": st.session_state.ricetta_corrente
            }
            st.success(f"'{st.session_state.nome_corrente}' salvata in memoria!")
    
    st.markdown("---")
    col_fuc1, col_fuc2 = st.columns([1, 1])
    with col_fuc1:
        st.subheader("Aggiungi Ingrediente")
        if not st.session_state.listino:
            st.warning("Il listino è vuoto.")
        else:
            con_ricetta = st.form("form_ricetta", clear_on_submit=True)
            ingredienti_ordinati = sorted(list(st.session_state.listino.keys()))
            ing_selezionato = con_ricetta.selectbox("Scegli Ingrediente", ingredienti_ordinati)
            qta_inserita = con_ricetta.number_input("Quantità Netta (g o pz)", min_value=0.0, step=1.0, value=0.0)
            if con_ricetta.form_submit_button("Inserisci / Aggiorna"):
                if qta_inserita > 0:
                    dati_ing = st.session_state.listino[ing_selezionato]
                    costo_r = calcola_costo_reale(dati_ing['Prezzo'], dati_ing['Scarto'], qta_inserita, dati_ing['Unita'])
                    unita_visiva = "g/ml" if dati_ing['Unita'].lower() in ['kg', 'lt', 'l', 'litro'] else dati_ing['Unita']
                    st.session_state.ricetta_corrente[ing_selezionato] = {
                        "Qta Netta": qta_inserita,
                        "Unita": unita_visiva,
                        "Costo Reale €": costo_r
                    }
                    st.success(f"Aggiornato: {ing_selezionato}")
                elif qta_inserita == 0 and ing_selezionato in st.session_state.ricetta_corrente:
                    del st.session_state.ricetta_corrente[ing_selezionato]
                    st.warning(f"Rimosso: {ing_selezionato}")

    with col_fuc2:
        st.subheader("Ricetta in Lavorazione")
        if st.session_state.ricetta_corrente:
            df_ric = pd.DataFrame.from_dict(st.session_state.ricetta_corrente, orient='index').sort_index()
            st.dataframe(df_ric, width='stretch')
            peso_tot = sum([v['Qta Netta'] for v in st.session_state.ricetta_corrente.values() if v['Unita'] != 'pz'])
            st.metric("Peso Totale Netto (g/ml)", f"{peso_tot:g}")
            if st.button("Svuota Campi Ricetta"):
                st.session_state.ricetta_corrente = {}
                st.rerun()

    if st.session_state.ricetta_corrente:
        st.markdown("---")
        st.subheader("⚙️ Ricalcolo Dinamico")
        col_tipo1, col_tipo2 = st.columns(2)
        with col_tipo1:
            tipo_scala = st.radio("Metodo di ricalcolo:", ["Per Numero Porzioni", "Su Ingrediente Guida"])
        
        fattore = 1.0
        if tipo_scala == "Per Numero Porzioni":
            with col_tipo2:
                nuove_porzioni = st.number_input("Target Porzioni:", min_value=1, value=st.session_state.porzioni_correnti, step=1)
            fattore = nuove_porzioni / st.session_state.porzioni_correnti
        else:
            with col_tipo2:
                ing_guida = st.selectbox("Scegli ingrediente da scalare:", sorted(list(st.session_state.ricetta_corrente.keys())))
                peso_disponibile = st.number_input(f"Peso disponibile ({st.session_state.ricetta_corrente[ing_guida]['Unita']}):", min_value=0.1, value=float(st.session_state.ricetta_corrente[ing_guida]['Qta Netta']))
            fattore = peso_disponibile / st.session_state.ricetta_corrente[ing_guida]['Qta Netta']

        st.info(f"Fattore di scala applicato: {fattore:.3f}x")
        ricetta_ricalcolata = {}
        for k, v in st.session_state.ricetta_corrente.items():
            ricetta_ricalcolata[k] = {
                "Qta Originale": v['Qta Netta'],
                "Qta Ricalcolata": round(v['Qta Netta'] * fattore, 1), 
                "Unita": v['Unita']
            }
        st.dataframe(pd.DataFrame.from_dict(ricetta_ricalcolata, orient='index'), width='stretch')

# ==========================================
# TAB 3: L'ANALISI
# ==========================================
with tab3:
    st.header("Analisi Costi e Margini")
    
    import json

    # Inizializzazione base
    if "config_spese" not in st.session_state:
        st.session_state.config_spese = {"Energia (%)": 5.0, "Forza Lavoro (%)": 25.0, "Locazione (%)": 10.0, "Spesa Extra (%)": 2.0}

    # --- CARICAMENTO CON DIALOGO ---
    uploaded_file = st.file_uploader("Carica file configurazione spese (JSON)", type=['json'])
    if uploaded_file is not None:
        try:
            st.session_state.config_spese = json.load(uploaded_file)
            st.success("Configurazione caricata correttamente!")
        except Exception as e:
            st.error(f"Errore nel caricamento: {e}")

    # --- CALCOLO ---
    if st.session_state.ricetta_corrente:
        costo_materia_prima = sum(v['Costo Reale €'] for v in st.session_state.ricetta_corrente.values())
        porzioni = st.session_state.porzioni_correnti
        
        incidenza_totale_pct = sum(st.session_state.config_spese.values()) / 100
        costo_porzione_materia = costo_materia_prima / porzioni
        costo_porzione_totale = costo_porzione_materia / (1 - incidenza_totale_pct)
        
        col_an1, col_an2, col_an3 = st.columns(3)
        with col_an1:
            st.metric("Food Cost Materia Prima", f"{costo_porzione_materia:.3f} €")
            st.metric("Costo Reale (incl. Spese)", f"{costo_porzione_totale:.3f} €")
            
        with col_an2:
            fc_target = st.number_input("Food Cost Target (%)", min_value=1.0, max_value=100.0, value=28.0, step=1.0)
            prezzo_suggerito = costo_porzione_totale / (fc_target / 100.0)
            st.info(f"Prezzo Suggerito: **€ {prezzo_suggerito:.2f}**")
            
        with col_an3:
            prezzo_menu = st.number_input("Prezzo di Vendita (€)", min_value=0.0, value=round(prezzo_suggerito, 2), step=0.5)
            if prezzo_menu > 0:
                margine_lordo = prezzo_menu - costo_porzione_totale
                fc_reale = (costo_porzione_totale / prezzo_menu) * 100
                st.metric("Margine Lordo", f"{margine_lordo:.2f}")
                if fc_reale <= fc_target: st.success(f"Food Cost: {fc_reale:.1f}% (OK!)")
                else: st.error(f"Food Cost: {fc_reale:.1f}% (Attenzione!)")

    # --- GESTIONE SPESE ---
    st.divider()
    st.subheader("Configurazione Incidenze")
    
    cols = st.columns(4)
    for key in st.session_state.config_spese:
        idx = list(st.session_state.config_spese.keys()).index(key)
        with cols[idx]:
            st.session_state.config_spese[key] = st.number_input(
                key, value=float(st.session_state.config_spese[key]), step=0.5, format="%.1f"
            )

    st.download_button(
        label="💾 Salva Configurazione Spese (JSON)",
        data=json.dumps(st.session_state.config_spese, indent=4),
        file_name="foodmgr_spese.json",
        mime="application/json"
    )
    
    st.info(f"Incidenza Totale in memoria: **{sum(st.session_state.config_spese.values()):.1f}%**")

    # --- FOOTER ---
    st.markdown("---")
    col_footer1, col_footer2 = st.columns([1, 8])

    with col_footer1:
        st.markdown(f'<img src="{LOGO_CUOCOGRAFO}" width="60">', unsafe_allow_html=True)

    with col_footer2:
        st.markdown("""
        <div style='font-size: 0.85em; color: #555; margin-top: 5px;'>
            <b>Food-Manager</b> | Progetto ideato e condiviso: Luca Chemello aKa CapZicco aKa Cuocografo  + G-AI<br>
            <i>Gestione professionale ricette e food cost - Immagini Digitaly since 2YK</i>
        </div>
        """, unsafe_allow_html=True)

if __name__ == "__main__":
    if getattr(sys, 'frozen', False):
        # Configura l'avvio automatico del server interno quando è un eseguibile
        sys.argv = [
            "streamlit",
            "run",
            os.path.abspath(sys.executable),
            "--global.developmentMode=false",
        ]
        sys.exit(stcli.main())
    else:
        # Se avviato normalmente da terminale/IDE, esegue il file standard
        pass