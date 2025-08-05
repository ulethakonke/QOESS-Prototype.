import streamlit as st
import time
import hashlib
import random

st.set_page_config(page_title="QOESS: Quantum Observer Effect Simulator", layout="centered")
st.title("🔐 QOESS - Quantum Observer Effect Security Simulator")

st.markdown("Simulate the encryption and collapse behavior of QOESS.\n"
            "Inspired by quantum mechanics: when unauthorized users observe, the data collapses.")

text = st.text_area("📝 Enter your sensitive data:")

# Simulated entropy injection
entropy = random.randint(100000, 999999)
basis_key = hashlib.sha256(str(entropy).encode()).hexdigest()[:16]

auth = st.radio("Are you the authorized user?", ["Yes", "No"])

if st.button("🔓 Attempt Access"):
    with st.spinner("Stabilizing quantum state..."):
        time.sleep(2)
        if auth == "Yes":
            st.success("✅ Access granted. Quantum state stabilized.")
            st.code(text or "No input detected", language="text")
            st.info(f"Key Basis: {basis_key}")
        else:
            st.error("❌ Unauthorized access! Data has collapsed.")
            scrambled = ''.join(random.sample(text, len(text))) if text else "##@@!!###"
            st.code(scrambled, language="text")
            st.warning("Data is now unrecoverable.")

st.caption("© QOESS Prototype 2025 | Quantum Lockdown Protocol Simulation")
