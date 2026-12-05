import streamlit as st
import random
from challenges import web_challenges, crypto_challenges, forensics_challenges, binary_challenges, stego_challenges

# Page configuration
st.set_page_config(
    page_title="CTF Challenge Generator",
    page_icon="💀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load custom CSS
with open('assets/style.css') as f:
    st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

# Map categories and derive progress from the challenges actually available
category_map = {
    "🌐 Web": web_challenges,
    "🔐 Crypto": crypto_challenges,
    "🔍 Forensics": forensics_challenges,
    "💻 Binary": binary_challenges,
    "🖼️ Steganography": stego_challenges
}
available_ids = {challenge["id"] for group in category_map.values() for challenge in group}

# Initialize session state; refresh totals after a challenge-set change
if 'score' not in st.session_state:
    st.session_state.score = 0
    st.session_state.solved = []
    st.session_state.current_challenge = None
    st.session_state.hint_level = 0
    st.session_state.feedback = None
    st.session_state.feedback_type = None
st.session_state.total_challenges = len(available_ids)

# Sidebar
with st.sidebar:
    st.markdown("# 💀 CTF Lab")
    st.markdown("---")
    
    category = st.selectbox(
        "Select Category",
        list(category_map.keys()),
        key="category_select"
    )
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Score", st.session_state.score)
    with col2:
        solved_count = len(set(st.session_state.solved) & available_ids)
        st.metric("Solved", f"{solved_count}/{st.session_state.total_challenges}")
    
    progress = (solved_count / st.session_state.total_challenges) * 100 if st.session_state.total_challenges > 0 else 0
    st.progress(progress / 100)
    
    st.markdown("---")
    
    if st.button("🔄 Reset Progress", use_container_width=True):
        st.session_state.score = 0
        st.session_state.solved = []
        st.session_state.current_challenge = None
        st.session_state.hint_level = 0
        st.session_state.feedback = None
        st.rerun()
    
    st.caption("💡 Click 'Generate' for a new challenge")

# Main content
col1, col2, col3 = st.columns([1, 6, 1])
with col2:
    st.markdown("""
        <div style="text-align: center; padding: 20px 0;">
            <h1 style="font-size: 3rem; text-shadow: 0 0 20px rgba(0,255,65,0.8);">
                ⚡ CTF Challenge Generator
            </h1>
            <p style="color: #00ff41; opacity: 0.7;">Test your hacking skills • Crack the flags</p>
        </div>
    """, unsafe_allow_html=True)

    col_gen1, col_gen2, col_gen3 = st.columns([1, 2, 1])
    with col_gen2:
        if st.button("⚡ Generate Challenge", use_container_width=True):
            challenges = category_map.get(category, [])
            if challenges:
                st.session_state.current_challenge = random.choice(challenges)
                st.session_state.hint_level = 0
                st.session_state.feedback = None
                st.balloons()
                st.rerun()

    st.markdown("---")

    if st.session_state.current_challenge:
        ch = st.session_state.current_challenge
        
        col1, col2, col3 = st.columns([2, 1, 1])
        with col1:
            st.markdown(f"### 🎯 {ch['title']}")
        with col2:
            difficulty_colors = {'Easy': '🟢', 'Medium': '🟡', 'Hard': '🔴'}
            st.markdown(f"**Difficulty:** {difficulty_colors.get(ch['difficulty'], '')} {ch['difficulty']}")
        with col3:
            st.markdown(f"**Points:** {ch['points']}")
        
        st.markdown("---")
        
        st.markdown(f"""
            <div style="background: rgba(0,255,65,0.05); padding: 20px; border-left: 3px solid #00ff41; border-radius: 4px;">
                <p style="color: #00ff41; font-size: 1.1rem;">{ch['description']}</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.markdown("---")
        
        col_input1, col_input2 = st.columns([3, 1])
        with col_input1:
            flag_input = st.text_input(
                "Enter flag:",
                placeholder="CTF{...}",
                key="flag_input",
                label_visibility="collapsed"
            )
        with col_input2:
            submit_button = st.button("🚀 Submit", use_container_width=True, key="submit_btn")
        
        if submit_button and flag_input:
            if flag_input == ch['flag']:
                if ch['id'] not in st.session_state.solved:
                    st.session_state.score += ch['points']
                    st.session_state.solved.append(ch['id'])
                    st.session_state.feedback = f"✅ Correct! +{ch['points']} points!"
                    st.session_state.feedback_type = "success"
                    st.balloons()
                else:
                    st.session_state.feedback = "⚠️ You already solved this challenge!"
                    st.session_state.feedback_type = "warning"
            else:
                st.session_state.feedback = "❌ Wrong flag. Try again!"
                st.session_state.feedback_type = "error"
            st.rerun()
        
        if st.session_state.feedback:
            if st.session_state.feedback_type == "success":
                st.success(st.session_state.feedback)
            elif st.session_state.feedback_type == "warning":
                st.warning(st.session_state.feedback)
            else:
                st.error(st.session_state.feedback)
        
        st.markdown("---")
        col_hint1, col_hint2 = st.columns([3, 1])
        with col_hint1:
            st.markdown("#### 💡 Need help?")
        with col_hint2:
            if st.button("Show Hint", use_container_width=True, key="hint_btn"):
                if st.session_state.hint_level < len(ch.get('hints', [])):
                    st.session_state.feedback = f"💡 Hint {st.session_state.hint_level + 1}: {ch['hints'][st.session_state.hint_level]}"
                    st.session_state.feedback_type = "info"
                    st.session_state.hint_level += 1
                else:
                    st.session_state.feedback = "⚠️ No more hints available!"
                    st.session_state.feedback_type = "warning"
                st.rerun()
        
        if st.session_state.feedback and st.session_state.feedback_type == "info":
            st.info(st.session_state.feedback)
        
        hints_used = st.session_state.hint_level
        total_hints = len(ch.get('hints', []))
        st.caption(f"📌 Hints used: {hints_used}/{total_hints}")
        
        if ch['id'] in st.session_state.solved:
            st.success("✅ **Already solved!**")
    
    else:
        st.info("👆 Click **Generate Challenge** to start solving!")

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #00ff41; opacity: 0.5; font-size: 0.8rem;">
        🔒 Cyber Security Lab • Built with Streamlit • For educational purposes
    </div>
""", unsafe_allow_html=True)