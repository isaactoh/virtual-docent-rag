import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "http://" + os.getenv("HOST") + ":" + os.getenv("PORT")

st.set_page_config(
    page_title="Ask Virtual Docent",
    page_icon="👨🏼‍💼",
    layout="centered"
)

st.title("Ask Virtual Docent")
st.write("Find out more about exhibits!")

def get_exhibits():
    response = requests.get(
        f"{BASE_URL}/exhibits",
        timeout=15
    )
    response.raise_for_status()

    return response.json()["exhibits"]

try:
    exhibits=get_exhibits()
except requests.RequestException as e:
    st.error(f"Could not connect to API: {e}")
    st.stop()

if not exhibits:
    st.warning("No exhibits found")
    st.stop()



with st.form("search_form"):
    exhibit = st.selectbox(
        "Choose exhibit",
        exhibits
    )

    query = st.text_input("Enter Question")

    submitted = st.form_submit_button("Search")

if submitted:
    if query.strip():
        with st.spinner("Searching..."):
            try:
                payload = {
                    "exhibit": exhibit,
                    "query": query
                }

                response = requests.post(
                    f"{BASE_URL}/search",
                    json=payload,
                    timeout=120
                )

                response.raise_for_status()
                result = response.json()

                st.divider()
                st.subheader("Answer")
                st.markdown(result["answer"])

            except Exception as e:
                st.error(f"Error: {e}")
    else:
        st.warning("Please enter a search query")