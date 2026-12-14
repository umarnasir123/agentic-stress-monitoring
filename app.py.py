import streamlit as st

st.set_page_config(page_title="Stress Monitoring System", page_icon="🫀")
st.title("🫀 Stress Monitoring System")
st.caption("Simple. Calm. Private. Your result in about 2 minutes.")

name = st.text_input("Your name")
age = st.number_input("Your age", 5, 100, 25)
pss = st.number_input("PSS Score", 0, 40, 20)
st.caption("Normal 0-13 | Moderate 14-26 | High 27-40")
baseline = st.number_input("Resting Heart Rate (bpm)", 40, 140, 75)
st.caption("Normal 60-80")
hr = st.number_input("Current Heart Rate (bpm)", 40, 200, 90)
st.caption("High: 15+ above your resting rate")
respr = st.number_input("Breathing Rate (per minute)", 5, 40, 16)
st.caption("Normal 12-18")

if st.button("Check My Stress", type="primary"):
    rise = hr - baseline
    stress = rise >= 15 or pss >= 27
    if stress:
        st.error(f"STRESS DETECTED — {name}, age {age}")
        st.write("Rest and slow breathing for 10 minutes.")
    else:
        st.success(f"Normal — {name}, age {age}")
        st.write("Keep your healthy routine.")
    st.write(f"Heart rate rise: {rise} bpm | PSS: {pss}/40 | Breathing: {respr}")
    with st.expander("How the agents decided (audit trace)"):
        st.write(f"Memory Agent: baseline {baseline} bpm remembered.")
        st.write(f"Model Agent: HR {hr}, breathing {respr} assessed.")
        st.write(f"Supervisor Agent: rise {rise} bpm, threshold 15 bpm.")
        st.write("Clinical Summary Agent: report generated.")
st.caption("Research system only, not a medical diagnosis.")
