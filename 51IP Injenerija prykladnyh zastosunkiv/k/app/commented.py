import pandas as pd
import streamlit as st
from statsmodels.tsa.statespace.sarimax import SARIMAX

# Налаштовуємо заголовок вкладки браузера та широке розташування елементів на сторінці
st.set_page_config(page_title="Прогнозер погоди", layout="wide")
st.title("Прогнозер погоди")

# Словники для перекладу технічних назв (ключів) у зрозумілий для користувача вигляд
CITIES = {"kyiv": "Київ", "zaporizhzhia": "Запоріжжя", "dnipro": "Дніпро"}
VARS = {
    "temperature_c": "Температура (°C)",
    "humidity_pct": "Вологість (%)",
    "pressure_hpa": "Тиск (гПа)",
}


# Кешуємо завантаження CSV-файлу на 10 хвилин (600 секунд), щоб не читати диск при кожній зміні інтерфейсу
@st.cache_data(ttl=600)
def load_history(city: str) -> pd.DataFrame:
    # Читаємо файл, одразу перетворюємо колонку "timestamp" на дати та робимо її індексом таблиці
    return pd.read_csv(
        f"data/{city}.csv", parse_dates=["timestamp"], index_col="timestamp"
    )


# Кешуємо результат роботи моделі на 10 хвилин; вимикаємо стандартний спінер, бо покажемо власний
@st.cache_data(ttl=600, show_spinner=False)
def run_sarima(series: pd.Series, horizon: int) -> pd.Series:
    # Беремо останні 720 годин (30 діб), приводимо до float та явно задаємо годинну частоту ("h").
    # Явна частота прибирає попередження statsmodels і дозволяє прогнозу автоматично отримати правильні дати.
    train = series.astype(float).iloc[-720:].asfreq("h")

    # Ініціалізуємо та навчаємо модель SARIMA:
    # order=(1, 1, 0) — несезонна частина (авторегресія, диференціювання, ковзне середнє)
    # seasonal_order=(1, 0, 0, 24) — добова сезонність із періодом 24 години
    # enforce_stationarity/invertibility=False — пом'якшує обмеження на коефіцієнти для стабільної збіжності
    fitted = SARIMAX(
        train,
        order=(1, 1, 0),
        seasonal_order=(1, 0, 0, 24),
        enforce_stationarity=False,
        enforce_invertibility=False,
    ).fit(
        disp=False, maxiter=50
    )  # disp=False вимикає технічний лог оптимізації; maxiter=50 обмежує час навчання

    # Генеруємо прогноз на задану кількість годин уперед
    return fitted.forecast(steps=horizon)


# Усі елементи керування групуємо на бічній панелі
with st.sidebar:
    # Вибір міста, погодного показника та горизонту прогнозу
    city = st.selectbox("Місто", CITIES, format_func=CITIES.get)
    var = st.selectbox("Показник", VARS, format_func=VARS.get)
    horizon = st.selectbox(
        "Горизонт прогнозу", [24, 48, 72, 168], format_func=lambda h: f"{h} год"
    )

    # Завантажуємо історичні дані для обраного міста
    hist = load_history(city)

    # Обмежуємо мінімальну дату так, щоб перед нею завжди було щонайменше 30 днів історії для навчання моделі
    min_date = (hist.index.min() + pd.Timedelta(days=30)).date()
    max_date = hist.index.max().date()

    # Вибір дати та часу, від яких будуватиметься прогноз (за замовчуванням — остання доступна дата, 23:00)
    date = st.date_input("Початкова дата", max_date, min_date, max_date)
    time = st.time_input(
        "Час", pd.Timestamp("23:00").time(), step=3600
    )  # step=3600 задає крок в 1 годину (у секундах)
    predict = st.button("Прогнозувати")

# Об'єднуємо обрану дату й час в єдину мітку часу (точку відліку)
cutoff = pd.Timestamp.combine(date, time)

# Відрізаємо історичні дані до точки відліку включно для обраного показника
observable = hist.loc[:cutoff, var]

# Готуємо словник для графіка: спочатку додаємо лише останні 168 годин (7 днів) історії
chart_data = {"Історія (7 днів)": observable.iloc[-168:]}

# Якщо натиснуто кнопку — запускаємо модель і додаємо серію з прогнозом до даних графіка
if predict:
    with st.spinner("Навчання моделі SARIMA…"):
        chart_data[f"Прогноз ({horizon} год)"] = run_sarima(observable, horizon)

# Виводимо заголовок графіка та будуємо лінійний графік (DataFrame об'єднає індекси історії й прогнозу)
st.subheader(f"{CITIES[city]} — {VARS[var]}")
st.line_chart(pd.DataFrame(chart_data))
