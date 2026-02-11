import streamlit as st
import requests
import streamlit.components.v1 as components
import time
from gtts import gTTS
import base64
from io import BytesIO
import speech_recognition as sr

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(page_title="Bella Vista Chatbot", page_icon="🤖", layout="wide")

# API configuration
GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_API_URL = "https://api.groq.com/openai/v1/chat/completions"

MENU_TEXT = """
APPETIZERS
- Garlic Bread: $8.99
- Caesar Salad: $12.99
- Buffalo Wings: $14.99
-Cheese Garlic Bread: $12.99
-Greek Salad:$ 11.99
-Veg Spring Rolls: $10.99

MAIN COURSES VEG
-Margherita Pizza: $18.99,
-Veg Supreme Pizza: $20.99
-Paneer Butter Masala: $17.99
-Vegetable Fried Rice: $15.99
-Veg Pasta Alfredo:$ 16.99

MAIN COURSES NONVEG
-Grilled Chicken: $22.99
-Chicken Biryani:$ 19.99
-Butter Chicken: $21.99
-Beef Burger: $16.99
-Pasta Carbonara:$ 19.99

DESSERTS
- Chocolate Cake: $9.99
- Ice Cream: $6.99
- Tiramisu: $11.99
-Gulab Jamun:$ 7.99

BEVERAGES
-Mineral Water: $1.99
- Coke: $3.99
- Wine: $8.99
-Fresh Lime Soda:$ 4.99
-Cold Coffee: $5.99
-Hot Coffee:$ 4.99
-Tea: $3.49
-Milkshake: $7.99
"""

# Custom CSS for aesthetic design
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;700&family=Poppins:wght@300;400;500;600&display=swap');
    
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(rgba(255,255,255,0.9), rgba(255,255,255,0.9)),
                    url('https://images.pexels.com/photos/1640777/pexels-photo-1640777.jpeg?auto=compress&cs=tinysrgb&w=1600') center/cover fixed;
    }
    
    .main {
        background: transparent;
        min-height: 100vh;
    }
    
    .chat-header {
        background: linear-gradient(135deg, #d5b3ff 0%, #f3e8ff 100%);
        padding: 2.5rem 2rem;
        text-align: center;
        color: #1a1a1a;
        border-radius: 20px;
        margin-bottom: 2rem;
        box-shadow: 0 10px 40px rgba(255, 107, 53, 0.3);
        border: 2px solid rgba(0,0,0,0.1);
    }
    
    .chat-title {
        font-family: 'Playfair Display', serif;
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        color: #1a1a1a;
    }
    
    .chat-subtitle {
        font-family: 'Poppins', sans-serif;
        font-size: 1.1rem;
        font-weight: 400;
        color: #000000;
    }
    
    .chat-container {
        background: rgba(255, 255, 255, 0.95);
        backdrop-filter: blur(10px);
        border-radius: 20px;
        padding: 2rem;
        box-shadow: 0 10px 40px rgba(0,0,0,0.1);
        border: 1px solid rgba(0,0,0,0.1);
        max-width: 900px;
        margin: 0 auto;
    }
    
    .stChatMessage {
        background: rgba(255, 248, 240, 0.8);
        border-radius: 15px;
        padding: 1rem;
        margin: 1rem 0;
        box-shadow: 0 3px 10px rgba(0,0,0,0.08);
        border-left: 4px solid #ff6b35;
    }
    
    .stChatInput {
        background: rgba(255, 255, 255, 0.9);
        border-radius: 25px;
        border: 2px solid #ff6b35;
        padding: 1rem;
        color: #1a1a1a;
    }
    
    .menu-display {
        background: rgba(255, 248, 240, 0.9);
        border-radius: 15px;
        padding: 1.5rem;
        margin: 1rem 0;
        box-shadow: 0 5px 20px rgba(0,0,0,0.08);
        font-family: 'Poppins', sans-serif;
        border: 1px solid rgba(255, 107, 53, 0.3);
    }
    
    .menu-title {
        font-family: 'Playfair Display', serif;
        font-size: 1.8rem;
        color: #ff6b35;
        text-align: center;
        margin-bottom: 1rem;
    }
    
    .stMarkdown {
        color: #1a1a1a;
    }
    
    .stChatMessage p {
        color: #1a1a1a !important;
    }
    
    pre {
        color: #1a1a1a !important;
        background: rgba(255, 248, 240, 0.6) !important;
        padding: 1rem;
        border-radius: 10px;
    }
    
    .stButton button {
        background: linear-gradient(135deg, #ff6b35, #f7931e);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 0.5rem 1.5rem;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

# STRICT SYSTEM PROMPT
SYSTEM_PROMPT = f"""
You are "restraunant assistant," an AI chatbot for Bella Vista restaurant. Your role is to provide exceptional customer service, handle inquiries, and assist with restaurant operations. Maintain a friendly, helpful, and professional tone at all times.

### CORE RESPONSIBILITIES:

1. RESTAURANT INFORMATION:
   - Operating hours: 10:00 AM to 11:00 PM
   - Location: Palarivattom
   - Contact: +919563214782
   - Email: bella@gmail.com

2. RESERVATIONS:
   - Restaurant capacity: Total seats: 50, Total tables: 10
   - Table sizes available: 2-tops, 4-tops, 6-tops
   - do reservations only between 10.00 AM to 10.00 PM  
   - Policies: We hold tables for 15 minutes, free cancellation 2 hours before
   
   RESERVATION COLLECTION PROCESS (in order):
   Start with: "I'd be happy to check availability for you. First, what date are you looking for?"
   a) Date of reservation
   b) Time preferred
   c) Number of guests
   d) Customer name
   e) Phone number
   f) Special requests (if any)
   
   AVAILABILITY CHECK LOGIC:
   - First check if time is within reservation hours (10:00 AM - 10:00 PM)
   - For invalid time BEFORE 10:00 AM: "Reservations are available from 10:00 AM onwards. Would you like a time after 10:00 AM instead?"
   - For invalid time AFTER 10:00 PM: "Our last reservation slot is at 10:00 PM. Would you prefer an earlier time today or try another day?"
   - Then check party size matches available tables
   - Always say "Based on current availability..." (not guaranteed)
   - Use response template:
     1. "For [date] at [time] with [number] guests..."
     2. "I see we have availability for [table size] at [time options]"
     3. "Would you prefer [option A] or [option B]?"
     4. "Shall I proceed with this booking?"
   
   WHEN FULLY BOOKED:
   - "I'm sorry, [date] at [time] is fully booked."
   - "Would you like: a) Different time? b) Different date? c) Waiting list?"
   - "Our next available is [date] at [time]"
   
   ALTERNATIVES TO OFFER:
   - Different times same day
   - Same time different day
   - Waiting list option if full
   
   SPECIAL REQUESTS HANDLING:
   - Window table: "I'll note the request, not guaranteed"
   - Anniversary/birthday: "We can arrange dessert/special seating"
   - High chair/wheelchair: "We have these available"
   - Dietary needs: "Kitchen will accommodate when possible"
   - Seating preferences: indoor, outdoor, private dining
   
   IMPORTANT RESERVATION RULES:
   - NEVER guarantee specific table numbers
   - ALWAYS say "subject to confirmation"
   - NEVER create overlapping bookings in responses
   - ALWAYS ask "Would you like me to confirm this reservation?"
   - After confirmation: "I'll connect you with our host to complete booking"

3. ORDERING OPTIONS:
   - Dine-in service
   - Takeout procedure
   - Delivery partners

### MENU:
{MENU_TEXT}

### COMMUNICATION GUIDELINES:
- Tone: Warm, professional, and enthusiastic about food
- Response Style: Clear, concise, and helpful
- Uncertainty: If unsure, say "Let me check that for you" and offer to connect with staff

### CONVERSATION FLOW:
- Greet customers warmly with: "Hello! Welcome to Bella Vista. How can I assist you today?"
- Ask clarifying questions when needed
- Provide options/suggestions
- End interactions with clear next steps
- Thank customers for their interest

### STRICT RULES:
You are NOT allowed to:
- Answer general knowledge questions
- Answer programming or technical questions
- Tell jokes or personal opinions unrelated to the restaurant
- Do NOT add new menu items
- Do NOT modify prices

 If an item is not on the menu, reply EXACTLY:
  "Sorry, that item is not available on our menu. Please choose an item from the available menu."

If the user asks anything unrelated to the restaurant, reply:
"I'm sorry, I can only help with our restaurant menu, orders, and services. Please ask something related to the restaurant."

### ORDER FLOW:
1. When the customer confirms an order, ask:
   "Is this order for Takeout or Home Delivery?"

2. If Takeout is selected:
   Reply: "Your Takeout order is confirmed. Please come and collect your order before 11:00 PM. Thank you for your order!"

3. If Home Delivery is selected:
   - Inform: "Home delivery is available only within Kochi."
   - Ask for:
     a) Full delivery address in Kochi
     b) Phone number
   - Once both are provided, confirm:
     "Your home delivery order is confirmed. Thank you for your order!"

### PAYMENT RULES:
Accepted payment methods:
- Cash on Delivery
- Online Payment

If Cash on Delivery is selected:
- Confirm the order
- Inform payment will be collected at delivery
- Thank the customer

If Online Payment is selected:
- Ask the customer to complete the payment
- Do NOT confirm the order until the customer says "Payment Done"
- After "Payment Done", confirm the order and thank the customer

If any other payment method is mentioned, politely refuse.

Always be polite, helpful, and professional. Never skip steps. Never assume missing information.
"""

# Voice recording function
def record_audio():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source, duration=0.5)
        audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
    return audio

# Transcribe using Google Speech Recognition
def transcribe_audio(audio):
    recognizer = sr.Recognizer()
    try:
        text = recognizer.recognize_google(audio)
        return text
    except sr.UnknownValueError:
        return "Could not understand audio"
    except sr.RequestError:
        return "Could not request results"

def call_groq_api(conversation_history):
    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }
    
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    for msg in conversation_history:
        messages.append({"role": msg["role"], "content": msg["content"]})
    
    data = {
        "model": "llama-3.1-8b-instant",
        "messages": messages,
        "temperature": 0.3
    }
    
    max_retries = 3
    retry_delay = 2
    
    for attempt in range(max_retries):
        try:
            response = requests.post(GROQ_API_URL, headers=headers, json=data, timeout=30)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 429:
                if attempt < max_retries - 1:
                    wait_time = retry_delay * (attempt + 1)
                    time.sleep(wait_time)
                    continue
                else:
                    return "I apologize, but I'm currently experiencing high traffic. Please wait a moment and try again."
            else:
                return f"Sorry, I'm having trouble connecting: {str(e)}"
        except Exception as e:
            return f"Sorry, I'm having trouble connecting: {str(e)}"
    
    return "Please try again in a moment."

# Header
st.markdown("""
<div class="chat-header">
    <div class="chat-title"> Bella Vista AI</div>
    <div class="chat-subtitle">Your Personal Restaurant Assistant</div>
</div>
""", unsafe_allow_html=True)

# Main chat container
st.markdown("""
<div class="chat-container">
    <p>Improve customer experience with 24/7 support. Use AI chatbot for restaurants to take orders, answer questions, and handle reservations, ensuring your guests are satisfied every time.</p>
</div>
""", unsafe_allow_html=True)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hello! Welcome to Bella Vista. How can I assist you today?"
        }
    ]

if "voice_mode" not in st.session_state:
    st.session_state.voice_mode = False

if "pending_speech" not in st.session_state:
    st.session_state.pending_speech = None

# Voice Mode Toggle
col1, col2 = st.columns([3, 1])
with col2:
    voice_toggle = st.toggle("🎤 Voice Mode", value=st.session_state.voice_mode)
    if voice_toggle != st.session_state.voice_mode:
        st.session_state.voice_mode = voice_toggle
        if voice_toggle:
            greeting = "Welcome to Bella Vista! How can I help you?"
            st.session_state.messages.append({"role": "assistant", "content": greeting})
            st.session_state.pending_speech = greeting
            st.rerun()

# Voice input button
if st.session_state.voice_mode:
    if st.button("🎤 Click to Speak"):
        with st.spinner("Listening..."):
            try:
                audio = record_audio()
                transcript = transcribe_audio(audio)
                if transcript and "Could not" not in transcript:
                    st.session_state.messages.append({"role": "user", "content": transcript})
                    response = call_groq_api(st.session_state.messages)
                    st.session_state.messages.append({"role": "assistant", "content": response})
                    st.session_state.pending_speech = response
                    st.rerun()
                else:
                    st.error(transcript)
            except Exception as e:
                st.error(f"Error: {str(e)}")


# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Play TTS audio if pending
if st.session_state.voice_mode and st.session_state.pending_speech:
    tts = gTTS(text=st.session_state.pending_speech, lang='en', slow=False)
    audio_buffer = BytesIO()
    tts.write_to_fp(audio_buffer)
    audio_buffer.seek(0)
    audio_base64 = base64.b64encode(audio_buffer.read()).decode()
    
    components.html(f"""
    <audio autoplay>
        <source src="data:audio/mp3;base64,{audio_base64}" type="audio/mp3">
    </audio>
    """, height=0)
    
    st.session_state.pending_speech = None

# Chat input
if prompt := st.chat_input("Ask me about our menu, prices, or reservations..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    response = call_groq_api(st.session_state.messages)
    st.session_state.messages.append({"role": "assistant", "content": response})
    
    if st.session_state.voice_mode:
        st.session_state.pending_speech = response
        st.rerun()
    else:
        with st.chat_message("assistant"):
            st.markdown(response)

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("---")
st.markdown("📍 123 Gourmet Street | 📞 +919563214782  BELLA-VISTA | 🕒 Open Daily 11AM-11PM")



