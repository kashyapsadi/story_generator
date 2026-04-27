import streamlit as st
import google.generativeai as genai

# --- 1. API SETUP ---
API_KEY = "AIzaSyA1QTReOCoH4v7ZzKHHdoPUZ0SCe2BBr5o"
genai.configure(api_key=API_KEY)

# --- 2. DYNAMIC MODEL CHECK (Prevents 404 Error) ---
@st.cache_resource
def load_model():
    try:
        # Check available models on your API key
        available = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        # Use the best available one
        if 'models/gemini-1.5-flash' in available:
            return 'gemini-1.5-flash'
        elif 'models/gemini-pro' in available:
            return 'gemini-pro'
        return available[0] if available else 'gemini-pro'
    except:
        return 'gemini-pro'

# --- 3. UI LAYOUT ---
st.set_page_config(page_title="Hindi Story AI", page_icon="✍️")

st.title("हिंदी कहानी जनरेटर ✍️")
st.write("अपनी पसंद की सेटिंग्स चुनें और कहानी प्राप्त करें।")

with st.sidebar:
    st.header("Settings")
    genre = st.selectbox(
        "शैली (Genre):",
        ["लोक डरावनी कथा (Folk Horror)", "रहस्य (Mystery)", "प्रेम कहानी (Romance)", "विज्ञान कथा (Sci-Fi)"]
    )
    
    length = st.select_slider(
        "लंबाई (Length):",
        options=["लघु (Short)", "मध्यम (Medium)", "विस्तृत (Long)"],
        value="मध्यम (Medium)"
    )
    
    creativity = st.slider("रचनात्मकता (Creativity):", 0.1, 1.0, 0.7)

topic = st.text_input("खास विषय (Optional):", placeholder="जैसे: पुरानी हवेली का राज...")

# --- 4. GENERATION LOGIC ---
if st.button("कहानी लिखें (Generate Story)"):
    model_name = load_model()
    
    with st.spinner(f"AI ({model_name}) कहानी लिख रहा है..."):
        try:
            model = genai.GenerativeModel(model_name)
            
            # Prompt construction
            prompt = f"""
            Write a professional story in Hindi.
            Genre: {genre}
            Length: {length}
            Theme: {topic if topic else 'Original plot'}
            
            Include a title and ensure high-quality Hindi grammar.
            """
            
            response = model.generate_content(
                prompt,
                generation_config={"temperature": creativity}
            )
            
            if response.text:
                st.markdown("---")
                st.markdown(response.text)
                st.download_button("Download Story", response.text, file_name="kahani.txt")
            else:
                st.error("Empty response from AI. Please try again.")
                
        except Exception as e:
            st.error(f"Error: {e}")
            st.info("Check your internet or API key quota.")

else:
    st.info("सेटिंग्स चुनें और 'कहानी लिखें' बटन दबाएं।")