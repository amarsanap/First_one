import streamlit as st
import random
import time

# 1. Page Config
st.set_page_config(page_title="Streamlit Cricket", page_icon="🏏")
st.title("🏏 The Final Over: Run Chase")

# 2. Game State Initialization
if 'score' not in st.session_state:
    st.session_state.update({
        'score': 0,
        'wickets': 0,
        'balls_left': 12,
        'target': 35,
        'history': [],
        'game_over': False
    })


def play_ball(shot_type):
    # Shot Logic: Risk vs Reward
    # (Runs Chance, Out Chance)
    modes = {
        "Defensive": {"runs": [0, 1, 2], "out_prob": 0.05},
        "Balanced": {"runs": [0, 1, 2, 3, 4], "out_prob": 0.15},
        "Aggressive": {"runs": [0, 4, 6], "out_prob": 0.35}
    }

    config = modes[shot_type]
    st.session_state.balls_left -= 1

    # Check for Wicket
    if random.random() < config['out_prob']:
        st.session_state.wickets += 1
        outcome = "☝️ WICKET! Caught at the boundary!"
    else:
        runs = random.choice(config['runs'])
        st.session_state.score += runs
        outcome = f"🏏 {runs} Run(s)!" if runs > 0 else "🌑 Dot Ball."

    st.session_state.history.append(f"Ball {12 - st.session_state.balls_left}: {outcome}")

    # Check Win/Loss
    if st.session_state.score >= st.session_state.target:
        st.session_state.game_over = True
    elif st.session_state.wickets >= 3 or st.session_state.balls_left <= 0:
        st.session_state.game_over = True


# 3. Scoreboard UI
col1, col2, col3 = st.columns(3)
col1.metric("Score", f"{st.session_state.score}/{st.session_state.wickets}")
col2.metric("Target", f"{st.session_state.target}")
col3.metric("Balls Left", f"🎾 {st.session_state.balls_left}")

# Progress Bar for the Chase
progress = min(st.session_state.score / st.session_state.target, 1.0)
st.progress(progress, text=f"Need {st.session_state.target - st.session_state.score} more runs")

# 4. Gameplay Logic
if not st.session_state.game_over:
    st.write("### 🏟️ Choose your shot:")
    c1, c2, c3 = st.columns(3)

    if c1.button("🛡️ Defensive", use_container_width=True):
        play_ball("Defensive")
        st.rerun()
    if c2.button("🏏 Balanced", use_container_width=True):
        play_ball("Balanced")
        st.rerun()
    if c3.button("🚀 Aggressive", use_container_width=True):
        play_ball("Aggressive")
        st.rerun()
else:
    if st.session_state.score >= st.session_state.target:
        st.balloons()
        st.success(
            f"🏆 YOU WON! Chased down {st.session_state.target} with {st.session_state.balls_left} balls to spare!")
    else:
        st.error(f"💔 YOU LOST! Final Score: {st.session_state.score}/{st.session_state.wickets}")

    if st.button("New Match"):
        for key in st.session_state.keys():
            del st.session_state[key]
        st.rerun()

# 5. Commentary Box
st.divider()
st.subheader("🎙️ Commentary Box")
for line in reversed(st.session_state.history[-6:]):
    st.write(line)