"""The Multiverse of Chatbots

A Streamlit application featuring multiple AI personas that users can interact with.
Each persona provides unique responses based on their character traits and expertise.
"""

import streamlit as st
import time
from typing import Literal

# ==========================================
# CONFIGURATION
# ==========================================
PERSONAS = {
    "A Motivational Guru ✨": {
        "icon": "🧘‍♀️",
        "description": "Provides uplifting and spiritual guidance"
    },
    "An Expert Hacker 💻": {
        "icon": "🔒",
        "description": "Offers technical insights and security expertise"
    },
    "A Software Architect ⚙️": {
        "icon": "🏗️",
        "description": "Discusses system design and architecture patterns"
    },
    "A Sincere Poet 🌅": {
        "icon": "🕊️",
        "description": "Shares poetic and philosophical perspectives"
    }
}

# ==========================================
# SIMULATED BACKEND (No API Key Required)
# ==========================================
def generate_local_response(query: str, persona_type: str) -> str:
    """
    Generates a response based on the selected persona.
    
    Args:
        query: User's input message
        persona_type: Selected AI persona
        
    Returns:
        A persona-specific response to the user's query
    """
    # Simulate network delay for realistic UX
    time.sleep(1.5)

    # Generate a local response based on the persona
    if persona_type == "A Motivational Guru ✨":
        return f"I have meditated on your words: '{query}'. The universe wants you to know that you are exactly where you need to be right now. Take a deep breath and trust the process."

    elif persona_type == "An Expert Hacker 💻":
        return f"Query '{query}' executed. I've bypassed the mainframes and run a local diagnostic. Your systems are secure and the payload is safely sandboxed. You're good to go."

    elif persona_type == "A Software Architect ⚙️":
        return f"Analyzing parameters for '{query}'. The system architecture dictates that we need to modularize this approach. Let's break it down into smaller, scalable components."

    elif persona_type == "A Sincere Poet 🌅":
        return f"You speak of '{query}', a whisper in the wind. The leaves rustle and speak this truth: even in the quietest moments, your voice echoes with profound beauty."

    return "Data retrieved successfully."

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="The Multiverse of Chatbots",
    page_icon="🌌",
    layout="wide"
)

# ==========================================
# FRONTEND UI SHELL (Seen by user)
# ==========================================
st.title("🌌 THE MULTIVERSE OF CHATBOTS")
st.write("Step across the veil of worlds and speak with any mind in the multiverse. The choice is yours.")
st.write("---")

# Create two columns for better layout
col_info, col_input = st.columns([1, 2])

with col_info:
    st.subheader("Available Personas")
    for persona_name, persona_info in PERSONAS.items():
        st.write(f"{persona_info['icon']} **{persona_name}**")
        st.caption(persona_info['description'])
        st.write("")

with col_input:
    st.subheader("Start a Conversation")
    
    # Persona Selector
    persona = st.selectbox(
        "WHO DO YOU WANT TO TALK TO?",
        list(PERSONAS.keys())
    )
    
    # User Input Field
    user_message = st.text_input(
        "Share your thoughts...",
        placeholder="Type your message here..."
    )
    
    # The Action Gate
    if st.button("🚀 SEND", use_container_width=True):
        if not user_message:
            st.warning("⚠️ Please share something to open the gateway.")
        else:
            # Show a temporary loading state
            with st.spinner('✨ Accessing the multiverse network...'):
                # Call the local simulation function
                final_response = generate_local_response(user_message, persona)

            st.success("✅ Message received and processed!")
            st.write("---")

            # Display the final, formatted output with visual columns
            response_col1, response_col2 = st.columns([1, 4])

            with response_col1:
                st.markdown(f"<h1>{PERSONAS[persona]['icon']}</h1>", unsafe_allow_html=True)

            with response_col2:
                st.write(final_response)
                st.write("**What else would you like to explore?**")

# ==========================================
# FOOTER
# ==========================================
st.write("---")
st.markdown(
    "<div style='text-align: center; color: #888;'>"
    "<small>🌌 THE MULTIVERSE OF CHATBOTS • A local AI experience with no API keys required</small>"
    "</div>",
    unsafe_allow_html=True
)
