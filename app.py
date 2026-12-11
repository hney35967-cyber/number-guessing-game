import random
import streamlit as st

st.set_page_config(page_title="Number Guessing Game", page_icon="🎯")


def init_game():
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.attempts = 0
    st.session_state.game_won = False
    st.session_state.message = "Make your first guess between 1 and 100!"
    st.session_state.status = "info"


if "secret_number" not in st.session_state:
    init_game()

st.title("🎯 Number Guessing Game")
st.write("I have selected a number between **1 and 100**. Can you guess it?")

col1, col2 = st.columns(2)
col1.metric("Attempts", st.session_state.attempts)
col2.metric("Range", "1 – 100")

guess = st.number_input(
    "Enter your guess",
    min_value=1,
    max_value=100,
    step=1,
    disabled=st.session_state.game_won,
)

if st.button("Submit Guess", disabled=st.session_state.game_won):
    st.session_state.attempts += 1

    if guess > st.session_state.secret_number:
        st.session_state.message = "Too High!"
        st.session_state.status = "warning"
    elif guess < st.session_state.secret_number:
        st.session_state.message = "Too Low!"
        st.session_state.status = "warning"
    else:
        st.session_state.message = (
            f"Congratulations! You guessed the correct number "
            f"({st.session_state.secret_number}) in {st.session_state.attempts} attempts."
        )
        st.session_state.status = "success"
        st.session_state.game_won = True

if st.session_state.status == "success":
    st.success(st.session_state.message)
elif st.session_state.status == "warning":
    st.warning(st.session_state.message)
else:
    st.info(st.session_state.message)

if st.button("Play Again"):
    init_game()
    st.rerun()
