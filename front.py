import streamlit as st
import requests

api_url = 'http://127.0.0.1:9000/predict'

st.title('Avacado')

fir_avo = st.number_input('Сила сопротивления')
hue_avo = st.number_input('Цветовой тон кожицы')
saturation_avo = st.number_input('Насыщенность цвета')
brightness_avo = st.number_input('Яркость кожицы')
color_avo = st.selectbox('Категория цвета', ['black', 'purple', 'green', 'dark green'])
sound_avo = st.number_input('Акустический отклик')
weight_avo = st.number_input('Масса плода')
size_avo = st.number_input('Объем плода')


avacado_data = {
    'firmness': fir_avo,
    'hue': hue_avo,
    'saturation': saturation_avo,
    'brightness': brightness_avo,
    'color_category': color_avo,
    'sound_db': sound_avo,
    'weight_g': weight_avo,
    'size_cm3': size_avo
}

if st.button('Предсказать'):
    try:
        answer = requests.post(api_url, json=avacado_data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f'Result: {result.get('Answer')}')
        else:
            st.error(f'Ошибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось соединиться с API')