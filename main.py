import streamlit as st
def set_bg_image():
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("https://www.meme-arsenal.com/memes/0dad556c3aaa0fb4a164c0a890e3e569.jpg");
            background-attachment: fixed;
            background-size: cover;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

# Настройка страницы (иконка и заголовок вкладки)
st.set_page_config(page_title="С Днем Рождения!", page_icon="🎂")

st.title("🎂 С Днем Рождения Мария!")
st.write("Пройди этот опрос, чтобы получить секретную ссылку!")

# Список вопросов. Добавь сюда свои 8 штук по образцу.
questions = [
    {"q": "када мы первый раз пошли гулять?", "a" : "23/06/2025", "options": ["23/05/2025", "23/06/2025", "31/06/2025"]},
    {"q": "с кем был самый первый эдит который я те скинул?", "a": "с Кристофером Молтисанти", "options": ["с Кристофером Молтисанти", "с Солом Гудманом", "с Тони Сопрано"]},
    {"q": "сколько те лет по 5-ти бальной шкале?", "a" : "2.5", "options": ["2.5" , "1.6" , "2"]},
    {"q": "када у меня др?(число.месяц)", "a" : "21.11", "options": ["11.12", "12.11", "21.11"]},
    {"q": "пепе/ватафа/шнеля?", "a" : "пепе", "options": ["пепе", "ватафа", "шнеля"]},
    {"q": "сколько мне лет по 5-ти бальной шкале?", "a" : "2.5", "options": ["2.5", "1.7", "3"]},
    {"q": "скок полных лет муське?", "a" : "3", "options": ["5", "3", "4"]},
    {"q": "трусы-слон или трусы с волком?", "a" : "трусы с волком", "options": ["трусы с волком", "трусы-слон"]},
]

# Создаем форму
with st.form("quiz"):
    user_answers = []
    for i, item in enumerate(questions):
        st.subheader(f"Вопрос №{i + 1}")
        # Создаем радио-кнопки для каждого вопроса
        ans = st.selectbox(
            item["q"],
            item["options"],
            index=None,
            placeholder="Выбери ответ...",
            key=f"q{i}"
        )
        user_answers.append(ans)

    # Кнопка отправки в конце формы
    submit = st.form_submit_button("Проверить результат")

if submit:
    # Считаем баллы
    score = 0
    for i, item in enumerate(questions):
        if user_answers[i] == item["a"]:
            score += 1

    if score >= 6:
        st.balloons()  # Праздничный эффект
        st.success(f"respect! Твой результат: {score} из {len(questions)}")
        st.markdown("### 🎁 Твой подарок здесь:")
        st.write("https://drive.google.com/file/d/1uz5qyTrQBp7qoTleOJMdDvVcr_wUlF0i/view?usp=sharing")
    else:
        st.error(f"Едрид Мадрид! Ты набрала {score}. Нада минимум 6. Попробуй еще раз!")