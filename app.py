import streamlit as st
import datetime
import pandas as pd
import uuid

# --- KONFIGURACJA STRONY ---
st.set_page_config(
    page_title="System Budowania Zespołów IIM UZ",
    page_icon="⚙️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- STYLE CSS (Estetyka Instytutu: Ciemna Zieleń i Szarości) ---
st.markdown("""
    <style>
    /* Nagłówki */
    h1, h2, h3 {
        color: #2E5A35; /* Ciemna zieleń */
    }
    /* Pasek boczny */
    [data-testid="stSidebar"] {
        background-color: #f0f2f6;
    }
    /* Karty pracowników (imitacja ramki) */
    div.employee-card {
        background-color: white;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #ddd;
        box-shadow: 2px 2px 5px rgba(0,0,0,0.1);
        margin-bottom: 10px;
    }
    /* Przycisk zatwierdzania */
    div.stButton > button {
        background-color: #2E5A35;
        color: white;
        border-radius: 5px;
    }
    div.stButton > button:hover {
        background-color: #3e7a48;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

# --- INICJALIZACJA DANYCH (MOCK DATA) ---
# Używamy st.session_state, aby dane przetrwały przeładowania strony
if 'employees' not in st.session_state:
    # Dane oparte na strukturze z pracy dyplomowej (ID, Specjalizacja)
    st.session_state.employees = [
        # Automatyka i robotyka (AR)
        {"id": "AR1", "name": "Dr inż. Piotr Automatyk", "spec": "Automatyka i robotyka", "status": "Dostępny"},
        {"id": "AR2", "name": "Mgr inż. Anna Robot", "spec": "Automatyka i robotyka", "status": "Ograniczona dostępność"},
        {"id": "AR3", "name": "Dr Janusz Sterownik", "spec": "Automatyka i robotyka", "status": "Brak dostępności"},
        
        # Budowa maszyn (BM)
        {"id": "BM1", "name": "Prof. Radosław Konstruktor", "spec": "Budowa maszyn", "status": "Dostępny"},
        {"id": "BM2", "name": "Dr inż. Paweł Maszynowy", "spec": "Budowa maszyn", "status": "Dostępny"},
        {"id": "BM3", "name": "Mgr inż. Tomasz CAD", "spec": "Budowa maszyn", "status": "Ograniczona dostępność"},
        {"id": "BM4", "name": "Dr inż. Ewa Mechanik", "spec": "Budowa maszyn", "status": "Brak dostępności"},

        # Inżynieria materiałowa (IM)
        {"id": "IM1", "name": "Dr inż. Maria Stal", "spec": "Inżynieria materiałowa", "status": "Dostępny"},
        {"id": "IM2", "name": "Mgr inż. Adam Polimer", "spec": "Inżynieria materiałowa", "status": "Ograniczona dostępność"},

        # Inżynieria wytwarzania (IW)
        {"id": "IW1", "name": "Dr inż. Krzysztof CNC", "spec": "Inżynieria wytwarzania", "status": "Dostępny"},
        {"id": "IW2", "name": "Mgr inż. Beata Wtrysk", "spec": "Inżynieria wytwarzania", "status": "Dostępny"},

        # Zarządzanie produkcją (ZP)
        {"id": "ZP1", "name": "Dr hab. Katarzyna Lider", "spec": "Zarządzanie produkcją", "status": "Ograniczona dostępność"},
        {"id": "ZP2", "name": "Mgr inż. Michał Lean", "spec": "Zarządzanie produkcją", "status": "Brak dostępności"},
        {"id": "ZP3", "name": "Dr inż. Joanna Jakość", "spec": "Zarządzanie produkcją", "status": "Dostępny"},

        # Specjalista BHP
        {"id": "BHP1", "name": "Dr inż. Robert Bezpieczny", "spec": "Specjalista BHP", "status": "Dostępny"},
        {"id": "BHP2", "name": "Mgr inż. Alicja Norma", "spec": "Specjalista BHP", "status": "Dostępny"},
    ]

if 'projects' not in st.session_state:
    st.session_state.projects = []

# Mapowanie statusów na kolory i emoji
STATUS_MAP = {
    "Dostępny": {"color": "green", "emoji": "🟢"},
    "Ograniczona dostępność": {"color": "orange", "emoji": "🟡"},
    "Brak dostępności": {"color": "red", "emoji": "🔴"}
}

# --- PASEK BOCZNY (MENU) ---
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/thumb/e/e4/Logo_Uniwersytetu_Zielonog%C3%B3rskiego.svg/1200px-Logo_Uniwersytetu_Zielonog%C3%B3rskiego.svg.png", width=100)
    st.title("IIM UZ Manager")
    st.markdown("---")
    menu_option = st.radio(
        "Nawigacja",
        ["Panel Główny", "Nowy Projekt", "Lista Pracowników", "Zespoły"]
    )
    st.markdown("---")
    st.info("System wspomagania decyzji w procesie doboru kadr do projektów B+R.")

# --- WIDOK: PANEL GŁÓWNY ---
if menu_option == "Panel Główny":
    st.header("👋 Witaj w systemie Instytutu Inżynierii Mechanicznej")
    st.markdown("Aplikacja wspiera proces budowania zespołów do prac zleconych oraz projektów badawczo-rozwojowych.")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Liczba Pracowników", len(st.session_state.employees))
    with col2:
        st.metric("Aktywne Projekty", len(st.session_state.projects))
    with col3:
        available_count = sum(1 for e in st.session_state.employees if e['status'] == "Dostępny")
        st.metric("Dostępni Specjaliści", available_count)

    st.markdown("### 📌 Ostatnie aktywności")
    if not st.session_state.projects:
        st.info("Brak zarejestrowanych projektów. Przejdź do zakładki 'Nowy Projekt', aby rozpocząć.")
    else:
        for proj in st.session_state.projects[-3:]:
            st.success(f"Utworzono zespół dla projektu: **{proj['name']}** ({proj['specialization']})")

# --- WIDOK: NOWY PROJEKT (GŁÓWNA LOGIKA) ---
elif menu_option == "Nowy Projekt":
    st.header("🛠️ Kreator Zespołu Projektowego")
    st.markdown("Postępuj zgodnie z krokami procedury, aby utworzyć nowy zespół.")

    # Krok 1: Dane podstawowe
    with st.expander("Krok 1: Rejestracja Projektu", expanded=True):
        col1, col2 = st.columns(2)
        with col1:
            proj_name = st.text_input("Nazwa projektu / Pracy zleconej")
        with col2:
            col_start, col_end = st.columns(2)
            with col_start:
                start_date = st.date_input("Data rozpoczęcia", datetime.date.today())
            with col_end:
                end_date = st.date_input("Data zakończenia", datetime.date.today() + datetime.timedelta(days=30))

    # Krok 2: Wybór specjalizacji
    st.markdown("### Krok 2: Określenie wymagań")
    specializations = [
        "Automatyka i robotyka", 
        "Budowa maszyn", 
        "Inżynieria materiałowa", 
        "Inżynieria wytwarzania", 
        "Zarządzanie produkcją", 
        "Specjalista BHP"
    ]
    selected_spec = st.selectbox("Wybierz wiodącą specjalizację projektu:", specializations)

    # Krok 3 & 4: Filtrowanie i Wyświetlanie
    st.markdown(f"### Krok 3: Dobór kadry ({selected_spec})")
    
    # Filtrujemy pracowników
    filtered_employees = [e for e in st.session_state.employees if e['spec'] == selected_spec]
    
    if not filtered_employees:
        st.warning("Brak pracowników o podanej specjalizacji w bazie.")
    else:
        st.write("Zaznacz pracowników, których chcesz powołać do zespołu:")
        
        # Formularz wyboru
        with st.form("team_selection_form"):
            selected_ids = []
            cols = st.columns(3) # Siatka 3 kolumn
            
            has_red_selected = False # Flaga dla pracowników niedostępnych

            for i, emp in enumerate(filtered_employees):
                with cols[i % 3]: # Rozłożenie kart w kolumnach
                    status_info = STATUS_MAP[emp['status']]
                    
                    # Wizualizacja karty pracownika
                    st.markdown(f"""
                    <div class="employee-card">
                        <b>{emp['id']}</b><br>
                        <span style="font-size: 1.1em;">{emp['name']}</span><br>
                        <small>{emp['spec']}</small><br>
                        <span style="color: {status_info['color']}; font-weight: bold;">
                            {status_info['emoji']} {emp['status']}
                        </span>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    # Checkbox do wyboru
                    is_selected = st.checkbox(f"Wybierz: {emp['name']}", key=emp['id'])
                    if is_selected:
                        selected_ids.append(emp)
                        if emp['status'] == "Brak dostępności":
                            has_red_selected = True

            st.markdown("---")
            
            # Logika Ostrzeżeń (Proces konsultacji z Dyrektorem)
            if has_red_selected:
                st.error("⚠️ **UWAGA:** Wybrano pracownika ze statusem 'Brak dostępności' (🔴).")
                st.warning("Zgodnie z procedurą IIM, ta decyzja wymaga bezpośredniej konsultacji z Dyrektorem Instytutu i jego ręcznej akceptacji przed rozpoczęciem prac.")
                director_approval = st.checkbox("Oświadczam, że uzyskałem akceptację Dyrektora Instytutu.")
            else:
                director_approval = True # Domyślnie true, jeśli nie ma konfliktów

            # Przycisk zatwierdzenia
            submit_btn = st.form_submit_button("Zatwierdź zespół")

            if submit_btn:
                if not proj_name:
                    st.warning("Proszę podać nazwę projektu.")
                elif not selected_ids:
                    st.warning("Proszę wybrać co najmniej jednego pracownika.")
                elif not director_approval:
                    st.error("Wymagana jest akceptacja Dyrektora dla pracowników niedostępnych.")
                else:
                    # Zapis projektu
                    new_project = {
                        "id": str(uuid.uuid4()),
                        "name": proj_name,
                        "start_date": start_date,
                        "end_date": end_date,
                        "specialization": selected_spec,
                        "team": selected_ids,
                        "created_at": datetime.datetime.now()
                    }
                    st.session_state.projects.append(new_project)
                    st.success("✅ Zespół został pomyślnie utworzony i projekt zarejestrowany!")
                    # Opcjonalnie: zaktualizuj statusy pracowników na "Ograniczona dostępność" (symulacja)
                    # To można rozbudować w przyszłości

# --- WIDOK: LISTA PRACOWNIKÓW ---
elif menu_option == "Lista Pracowników":
    st.header("📂 Baza Kadrowa Instytutu")
    
    # Filtry
    filter_col1, filter_col2 = st.columns(2)
    with filter_col1:
        spec_filter = st.multiselect("Filtruj wg specjalizacji", list(set(e['spec'] for e in st.session_state.employees)))
    with filter_col2:
        status_filter = st.multiselect("Filtruj wg dostępności", ["Dostępny", "Ograniczona dostępność", "Brak dostępności"])

    # Logika filtrowania
    display_employees = st.session_state.employees
    if spec_filter:
        display_employees = [e for e in display_employees if e['spec'] in spec_filter]
    if status_filter:
        display_employees = [e for e in display_employees if e['status'] in status_filter]

    # Tabela
    df = pd.DataFrame(display_employees)
    if not df.empty:
        # Dodanie kolumny z ikoną
        df['Status'] = df['status'].apply(lambda x: f"{STATUS_MAP[x]['emoji']} {x}")
        st.dataframe(
            df[["id", "name", "spec", "Status"]].rename(columns={"id": "ID", "name": "Imię i Nazwisko", "spec": "Specjalizacja"}),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("Brak wyników dla wybranych filtrów.")

# --- WIDOK: ZESPOŁY ---
elif menu_option == "Zespoły":
    st.header("📋 Zrealizowane i aktywne projekty")
    
    if not st.session_state.projects:
        st.info("Brak projektów w bazie.")
    else:
        for proj in reversed(st.session_state.projects):
            with st.expander(f"📂 {proj['name']} (Start: {proj['start_date']})"):
                st.markdown(f"**Specjalizacja wiodąca:** {proj['specialization']}")
                st.markdown(f"**Termin:** {proj['start_date']} - {proj['end_date']}")
                st.markdown("**Skład zespołu:**")
                
                team_df = pd.DataFrame(proj['team'])
                st.table(team_df[['id', 'name', 'status']].rename(columns={"id": "ID", "name": "Pracownik", "status": "Status w momencie doboru"}))