import streamlit as st
from auth import check_credentials
from widgets_demo import show_widgets_demo
from dashboards.data_science import show_data_science
from dashboards.cybersecurity import show_cybersecurity
from dashboards.it_ops import show_it_ops
from google import genai
from datetime import datetime

st.set_page_config(page_title="Multi-Dashboard App", layout="wide")

# Initialize session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.username = ""

# Login form
if not st.session_state.logged_in:
    st.title("Login")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if check_credentials(username, password):
            st.session_state.logged_in = True
            st.session_state.username = username
            st.success(f"Welcome {username}!")
        else:
            st.error("Invalid username or password")

# Show dashboards only after login
if st.session_state.logged_in:
    st.sidebar.title(f"Hello, {st.session_state.username}")
    
    page = st.sidebar.selectbox(
        "Select Page",
        [
            "My Home Page",
            "Widgets Demo",
            "My Cybersecurity Dashboard",
            "My Data Science Dashboard",
            "My IT Operations Dashboard",
            "My AI assistant"
        ]
    )

    if page == "My Home":
        st.title("Welcome to the Multi-Domain Platform")
        st.write("Please use the sidebar to switch dashboards.")

    elif page == "Widgets Demo":
        show_widgets_demo()
        st.title("1. Basic Page Elements")
        st.header("Headers and text")
        st.subheader("This is a subheader")
        st.caption("Small, grey caption text")
        st.write("""`st.write is very flexible - you can pass strings, numbers, dataframes, etc.""")
        st.text("Plain fixed-width text for code-like things.")
        st.markdown("""You can use **Markdown** here, including *italic* 
and `code`.""")
        st.divider()

    elif page == "My Data Science Dashboard":
        show_data_science()

    elif page == "My Cybersecurity Dashboard":
        show_cybersecurity()

    elif page == "My IT Operations Dashboard":
        show_it_ops()

    elif page == "My AI assistant":
        st.title("AI Assistant")
        #initialize conversation history
        if "conversation" not in st.session_state:
            st.session_state.conversation = [] #stores {"role": "user"/"assistant"}

        ai_engine = st.selectbox("Choose AI Engine", ["Gemini"])
        user_input = st.text_input("Ask something:")

        if st.button("Send"):
            if not user_input.strip():
                st.error("Please type a question!")
            else:
                try:
                    from google import genai
                    #intialize gemini client with api key from streamlit secrets
                    client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

                    st.session_state.conversation.append({"role": "user", "content": user_input})

                    #add real-time info (current date and time)
                    from datetime import datetime
                    current_date = datetime.now().strftime("%Y-%m-%d")
                    current_time = datetime.now().strftime("%H:%M:%S")

                    prompt = f"and the current date is {current_date}, Current time: {current_time}\n"
                    prompt += "The following is a conversation between a user and a helpful assistant"
                    for msg in st.session_state.conversation:
                        prompt += f"{msg['role']}: {msg['content']}\n"

                # Send prompt to Gemini
                    response = client.models.generate_content(
                        model="gemini-2.5-flash",
                        contents=prompt
                    )
                    
                    answer = getattr(response, "text", None)
                    if not answer:
                        answer = str(response)

                    #save ai response in conversation history 
                    st.session_state.conversation.append({"role": "assistant", "content": answer})

                except Exception as e:
                    st.error(f"Error contacting Gemini: {e}")

        #show conversation history
            st.markdown("### Conversation")
            for message in st.session_state.conversation:
                if message["role"] == "user":
                    st.markdown(f"<p style='color: blue;'><b>You:</b> {message['content']}</p>", unsafe_allow_html=True)
                else:
                    st.markdown(f"<p style='color: green; '><b>Gemini:</b> {message['content']}</p>", unsafe_allow_html=True)
                st.markdown("---")




        

