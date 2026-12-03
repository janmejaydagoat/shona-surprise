
import streamlit as st

st.set_page_config(
    page_title="For My Shona 💗",
    page_icon="🌷",
    layout="centered"
)

st.markdown("""
<style>
.stApp {
    background: linear-gradient(
        135deg, #ffe0eb, #fff2f7, #eadcff
    );
}

.block-container {
    max-width: 700px;
    padding-top: 60px;
}

h1, h2, p {
    color: #914568;
}

.stButton button {
    background: #f18bb3;
    color: white;
    border: none;
    border-radius: 35px;
    width: 100%;
    height: 55px;
    font-size: 20px;
    font-weight: bold;
}

.letter {
    background: white;
    border: 2px solid #ffb7d0;
    border-radius: 25px;
    padding: 30px;
    text-align: center;
    line-height: 2;
}
</style>
""", unsafe_allow_html=True)

if "count" not in st.session_state:
    st.session_state.count = 0

if "revealed" not in st.session_state:
    st.session_state.revealed = False

st.markdown("""
<h1 style="text-align:center">
HEEELOOOOO MERII SHONAAAA!!! 💗
</h1>
<h2 style="text-align:center">
I LOVEE YOUUU SOOO MUCHH!!! 🥹
</h2>
<h1 style="text-align:center">
🌸 🦋 🌷
</h1>
<p style="text-align:center">
CLICK RAPIDLY TO REVEAL SURPRISE!
</p>
""", unsafe_allow_html=True)

if not st.session_state.revealed:

    st.progress(st.session_state.count / 20)

    st.markdown(
        f"<p style='text-align:center'>"
        f"{st.session_state.count}/20 clicks 💗</p>",
        unsafe_allow_html=True
    )

    if st.button("TAP TAP TAP!!! 💌"):
        st.session_state.count += 1

        if st.session_state.count >= 20:
            st.session_state.revealed = True
            st.balloons()

        st.rerun()

else:

    st.balloons()

    st.markdown("""
    <div class="letter">

    <h1>YOU DID ITTT!! 💗</h1>

    <h2>To my favourite human 🌷</h2>

    <p>
    I just wanted to remind you of something...
    </p>

    <p>
    You are REALLY important to me.
    More than words can explain.
    </p>

    <p>
    Your existence makes ordinary days
    feel a little more special.
    </p>

    <p>
    I hope you never forget how loved,
    appreciated and special you are.
    </p>

    <h2>I LOVEEE YOUUU SO MUCHHH!! 💗</h2>

    <h1>🌸 🦋 💌 🌷</h1>

    <p>Made with lots of love ♡</p>

    </div>
    """, unsafe_allow_html=True)

    if st.button("READ AGAIN 💗"):
        st.session_state.count = 0
        st.session_state.revealed = False
        st.rerun()

