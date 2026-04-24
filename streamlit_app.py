from transformers import pipeline
import streamlit as st

st.title('Aplikacja NLP')
st.write(
    'Ta aplikacja pozwala na analizę wydźwięku emocjonalnego tekstu po angielsku oraz na przetłumaczenie tekstu z angielskiego na niemiecki.')

st.divider()

selected_option = st.selectbox(
    "Wybierz, co chcesz zrobić:",
    (
        "Analiza emocji w tekście (EN)",
        "Tłumaczenie tekstu (EN → DE)",
    ),
)

user_text = st.text_area(label="Wpisz tutaj tekst po angielsku:")

if user_text:
    if selected_option == "Analiza emocji w tekście (EN)":
        with st.spinner('Trwa analiza emocji...'):
            sentiment_model = pipeline("sentiment-analysis")
            result = sentiment_model(user_text)
        st.success('Analiza zakończona!')
        st.write(result)

    elif selected_option == "Tłumaczenie tekstu (EN → DE)":
        with st.spinner('Trwa tłumaczenie...'):
            translation_model = pipeline("translation_en_to_de", model="Helsinki-NLP/opus-mt-en-de")
            result = translation_model(user_text)
        st.success('Tłumaczenie ukończone!')
        st.write(result[0]['translation_text'])

st.divider()
st.caption('Numer indeksu: s28827')