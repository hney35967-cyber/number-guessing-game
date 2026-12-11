import random
import streamlit as st

st.set_page_config(page_title="Number Guessing Game Pro", page_icon="🎯", layout="centered")

DIFFICULTIES = {
    "Easy (1–50, Unlimited Attempts)": {"min": 1, "max": 50, "max_attempts": None},
    "Medium (1–100, 10 Attempts)": {"min": 1, "max": 100, "max_attempts": 10},
    "Hard (1–500, 10 Attempts)": {"min": 1, "max": 500, "max_attempts": 10},
}


def init_stats():
    if "stats" not in st.session_state:
        st.session_state.stats = {
            "played": 0,
            "won": 0,
            "best_attempts": None,
        }


def start_new_game(min_val: int, max_val: int, max_attempts: int | None):
    st.session_state.min_val = min_val
    st.session_state.max_val = max_val
    st.session_state.max_attempts = max_attempts
    st.session_state.secret_number = random.randint(min_val, max_val)
    st.session_state.attempts = 0
    st.session_state.history = []
    st.session_state.game_over = False
    st.session_state.won = False
    st.session_state.feedback = (
        "info",
        f"Guess a number between **{min_val}** and **{max_val}**!",
    )


def get_proximity_hint(guess: int, secret: int, span: int) -> str:
    diff = abs(guess - secret)
    ratio = diff / max(span, 1)
    if ratio <= 0.03:
        return "🔥 Boiling (Super Close!)"
    if ratio <= 0.08:
        return "♨️ Hot"
    if ratio <= 0.20:
        return "🌤️ Warm"
    return "❄️ Cold"


init_stats()

# --- Sidebar: Settings & Scoreboard ---
with st.sidebar:
    st.header("⚙️ Game Settings")
    mode = st.selectbox("Select Difficulty", [*DIFFICULTIES.keys(), "Custom"])

    if mode == "Custom":
        c1, c2 = st.columns(2)
        min_val = int(c1.number_input("Min", value=1, step=1))
        max_val = int(c2.number_input("Max", value=200, min_value=min_val + 1, step=1))
        limit_on = st.checkbox("Limit Attempts", value=True)
        max_attempts = (
            int(st.number_input("Max Attempts", min_value=1, max_value=100, value=8, step=1))
            if limit_on
            else None
        )
    else:
        cfg = DIFFICULTIES[mode]
        min_val, max_val, max_attempts = cfg["min"], cfg["max"], cfg["max_attempts"]

    if st.button("🔄 Start / Reset Game", use_container_width=True):
        start_new_game(min_val, max_val, max_attempts)
        st.rerun()

    st.divider()
    st.header("🏆 Session Scoreboard")
    stats = st.session_state.stats
    s1, s2 = st.columns(2)
    s1.metric("Games Won", f"{stats['won']}/{stats['played']}")
    s2.metric(
        "Best Score",
        f"{stats['best_attempts']} tries" if stats["best_attempts"] else "—",
    )

# Initialize first round automatically
if "secret_number" not in st.session_state:
    start_new_game(min_val, max_val, max_attempts)

# --- Main Game Area ---
st.title("🎯 Number Guessing Game")

cur_min = st.session_state.min_val
cur_max = st.session_state.max_val
cur_limit = st.session_state.max_attempts
attempts = st.session_state.attempts

m1, m2, m3 = st.columns(3)
m1.metric("Range", f"{cur_min} – {cur_max}")
m2.metric("Attempts Used", attempts)
m3.metric(
    "Attempts Left",
    "∞" if cur_limit is None else max(cur_limit - attempts, 0),
)

if cur_limit is not None:
    remaining_ratio = max((cur_limit - attempts) / cur_limit, 0.0)
    st.progress(remaining_ratio)

# Input Form (supports pressing Enter)
with st.form("guess_form", clear_on_submit=False):
    guess = st.number_input(
        f"Enter your guess ({cur_min} to {cur_max}):",
        min_value=cur_min,
        max_value=cur_max,
        value=(cur_min + cur_max) // 2,
        step=1,
        disabled=st.session_state.game_over,
    )
    submitted = st.form_submit_button(
        "Submit Guess",
        type="primary",
        use_container_width=True,
        disabled=st.session_state.game_over,
    )

if submitted and not st.session_state.game_over:
    secret = st.session_state.secret_number
    st.session_state.attempts += 1
    attempts = st.session_state.attempts

    if guess == secret:
        st.session_state.game_over = True
        st.session_state.won = True
        st.session_state.stats["played"] += 1
        st.session_state.stats["won"] += 1
        best = st.session_state.stats["best_attempts"]
        if best is None or attempts < best:
            st.session_state.stats["best_attempts"] = attempts

        st.session_state.history.insert(
            0, {"Attempt": attempts, "Guess": guess, "Direction": "✅ Exact Match", "Closeness": "🎉 Winner!"}
        )
        st.session_state.feedback = (
            "success",
            f"Congratulations! You guessed **{secret}** in **{attempts}** attempt(s)!",
        )
        st.balloons()
    else:
        direction = "⬇️ Too High!" if guess > secret else "⬆️ Too Low!"
        closeness = get_proximity_hint(guess, secret, cur_max - cur_min)

        st.session_state.history.insert(
            0, {"Attempt": attempts, "Guess": guess, "Direction": direction, "Closeness": closeness}
        )

        if cur_limit is not None and attempts >= cur_limit:
            st.session_state.game_over = True
            st.session_state.stats["played"] += 1
            st.session_state.feedback = (
                "error",
                f"Game Over! You ran out of attempts. The correct number was **{secret}**.",
            )
        else:
            st.session_state.feedback = (
                "warning",
                f"**{direction}** — {closeness}",
            )

    st.rerun()

# Feedback Banner
level, msg = st.session_state.feedback
getattr(st, level)(msg)

# Play Again Button when round finishes
if st.session_state.game_over:
    if st.button("🎮 Play Another Round", type="primary", use_container_width=True):
        start_new_game(min_val, max_val, max_attempts)
        st.rerun()

# Guess History Table
if st.session_state.history:
    st.subheader("📜 Guess History")
    st.dataframe(st.session_state.history, use_container_width=True, hide_index=True)
