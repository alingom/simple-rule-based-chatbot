import streamlit as st
import json
from chatbot import SupportBot

# Configure page
st.set_page_config(
    page_title="Customer Support Chatbot",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .chat-message {
        padding: 1.5rem; border-radius: 0.5rem; margin-bottom: 1rem; display: flex
    }
    .chat-message.user {
        background-color: #e3f2fd; text-align: right
    }
    .chat-message.bot {
        background-color: #f5f5f5
    }
    .chat-message.user p {
        color: #1976d2; font-weight: 500
    }
    .chat-message.bot p {
        color: #424242; font-weight: 400
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'bot' not in st.session_state:
    st.session_state.bot = SupportBot()
    st.session_state.conversation = []
    st.session_state.user_name = None
    st.session_state.chat_started = False

# Title and Header
st.title("🤖 Customer Support Chatbot")
st.markdown("---")

# Sidebar with Help and Info
with st.sidebar:
    st.header("ℹ️ Help & Information")
    
    st.subheader("📋 How to Use")
    st.write("""
    1. **Enter your name** in the text box below
    2. **Type your question** in the chat input
    3. **The bot will respond** intelligently based on your query
    4. **Continue chatting** until you're satisfied
    5. **Type 'quit', 'exit', 'bye', etc.** to end the conversation
    
    The chatbot can help with:
    - 📦 **Product Questions**: Features, pricing, ordering
    - 🔧 **Technical Support**: Issues, errors, troubleshooting
    - 🔄 **Returns & Refunds**: Policies, exchanges
    - ❓ **General Questions**: Any other support needs
    """)
    
    st.subheader("🎯 Intent Categories")
    st.write("""
    The bot uses **intelligent keyword matching** to understand:
    
    - **Product Inquiries**: product, price, features, buy, order
    - **Tech Support**: technical, problem, error, bug, not working
    - **Returns**: return, refund, exchange, policy
    - **General Help**: how, what, when, help, information
    """)
    
    st.subheader("💡 Tips for Best Results")
    st.write("""
    - Be specific about your question
    - Use natural language
    - Include relevant keywords
    - The bot learns from your phrasing
    """)
    
    st.divider()
    st.markdown("**Created with ❤️ for better support**")

# Main Chat Interface
st.subheader("💬 Chat with Support")

# User name input
col1, col2 = st.columns([3, 1])
with col1:
    user_name = st.text_input("👤 What's your name?", placeholder="Enter your name...")
with col2:
    if st.button("Start Chat", use_container_width=True):
        if user_name.strip():
            st.session_state.user_name = user_name
            st.session_state.bot.name = user_name
            st.session_state.chat_started = True
            st.session_state.conversation = []
            st.success(f"Welcome {user_name}! 👋")
        else:
            st.error("Please enter your name to start!")

st.divider()

# Chat history display
if st.session_state.chat_started and st.session_state.user_name:
    st.markdown(f"**Chat with {st.session_state.user_name}**")
    
    # Display conversation history
    for msg in st.session_state.conversation:
        if msg["role"] == "user":
            st.markdown(f'<div class="chat-message user"><p>**You:** {msg["content"]}</p></div>', unsafe_allow_html=True)
        else:
            st.markdown(f'<div class="chat-message bot"><p>**Bot:** {msg["content"]}</p></div>', unsafe_allow_html=True)
    
    st.divider()
    
    # Chat input
    user_input = st.text_input(
        "Type your message...",
        placeholder="Ask about products, technical issues, returns, or anything else...",
        key="user_input"
    )
    
    if st.button("Send", use_container_width=True):
        if user_input.strip():
            user_input_lower = user_input.lower()
            
            # Add user message to conversation
            st.session_state.conversation.append({
                "role": "user",
                "content": user_input
            })
            
            # Check if user wants to exit
            if st.session_state.bot.make_exit(user_input_lower):
                st.session_state.conversation.append({
                    "role": "bot",
                    "content": "Thanks for reaching out. Have a great day!"
                })
                st.session_state.chat_started = False
                st.info("Chat ended. You can start a new conversation anytime!")
            else:
                # Get bot response
                bot_response = st.session_state.bot.match_reply(user_input_lower)
                st.session_state.conversation.append({
                    "role": "bot",
                    "content": bot_response.strip()
                })
            
            # Rerun to update display
            st.rerun()
    
    # Show response statistics
    if st.session_state.conversation:
        st.divider()
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Messages Sent", len([m for m in st.session_state.conversation if m["role"] == "user"]))
        with col2:
            st.metric("Bot Responses", len([m for m in st.session_state.conversation if m["role"] == "bot"]))
        with col3:
            st.metric("Conversation Length", len(st.session_state.conversation))

else:
    if not st.session_state.chat_started:
        st.info("👉 Please enter your name and click 'Start Chat' to begin!")
    
    # Show demo information
    st.markdown("""
    ### 🎮 Try the Chatbot Features
    
    Here are some example questions you can ask:
    
    **📦 Product Questions:**
    - "What are the product features?"
    - "What's the price?"
    - "How can I place an order?"
    
    **🔧 Technical Issues:**
    - "I'm getting an error, can you help?"
    - "The app keeps crashing"
    - "How do I troubleshoot this?"
    
    **🔄 Return Policies:**
    - "What's your return policy?"
    - "Can I get a refund?"
    - "How long do returns take?"
    
    **❓ General Questions:**
    - "How can you help me?"
    - "What services do you offer?"
    - "I need assistance"
    """)

st.divider()

# Footer
st.markdown("""
---
**Customer Support Chatbot** | Powered by Streamlit & Python  
*Type 'quit', 'exit', 'bye', 'goodbye', 'farewell', or 'pause' to end the conversation*
""")
