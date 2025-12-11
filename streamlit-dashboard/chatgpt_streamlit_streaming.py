import streamlit as st
from google import genai


st.title("AI Assistant")

    # Engine selection
ai_engine = st.selectbox("Choose AI Engine", ["OpenAI", "Gemini"])

    # User input
user_input = st.text_input("Ask something:")

    # Send button
if st.button("Send"):
    if not user_input.strip():
        st.error("Please type a question!")
    else:
        try:
            #initialize gemini client using streamlit secret
            client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])
            #send the user inpuy to gemini
            response = client.models.generate_content(
                  model="gemini-2.5-flash",
                  contents=user_input
            )
            # the new sdk returns the text directly
            answer = getattr(response, "text", None)
            if not answer:
                answer = str(response)
                #show the ai answer 
            st.markdown("**Gemini says:**")
            st.write(answer)

        except Exception as e:
             st.error(f"Error contacting Gemini: {e}")




