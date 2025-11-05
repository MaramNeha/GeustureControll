import streamlit as st
import subprocess
import os
import signal

st.set_page_config(page_title="Gesture Controller", page_icon="✋", layout="centered")

st.title("🖐 Gesture Controller Interface")
st.markdown("""
This app uses **MediaPipe** and **OpenCV** to control your system using hand gestures.
Use the buttons below to start or stop the gesture controller.
""")

# Path to the gesture script
GESTURE_SCRIPT = "Gesture_Controller.py"

# Store process ID in Streamlit session state
if "process" not in st.session_state:
    st.session_state.process = None

# Start Gesture Controller
if st.button("▶️ Start Gesture Controller"):
    if st.session_state.process is None:
        st.session_state.process = subprocess.Popen(["python", GESTURE_SCRIPT])
        st.success("Gesture Controller started! Press Enter in the camera window to stop it.")
    else:
        st.warning("Gesture Controller is already running.")

# Stop Gesture Controller
if st.button("⏹ Stop Gesture Controller"):
    if st.session_state.process is not None:
        os.kill(st.session_state.process.pid, signal.SIGTERM)
        st.session_state.process = None
        st.success("Gesture Controller stopped successfully!")
    else:
        st.info("No active process found.")

st.markdown("---")
st.caption("Developed using Streamlit + OpenCV + MediaPipe")
