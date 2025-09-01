import streamlit as st
import random

# List of sample quotes
QUOTES = [
    "The best way to predict the future is to invent it. – Alan Kay",
    "In the middle of difficulty lies opportunity. – Albert Einstein",
    "Success is not final, failure is not fatal: it is the courage to continue that counts. – Winston Churchill",
    "Do not watch the clock. Do what it does. Keep going. – Sam Levenson",
    "The only limit to our realization of tomorrow will be our doubts of today. – Franklin D. Roosevelt",
    "Act as if what you do makes a difference. It does. – William James",
]

# App title
st.set_page_config(page_title="Random Quote Generator", page_icon="📜")
st.title("📜 Random Quote Generator")

# Button to generate random quote
if st.button("Get a Random Quote"):
    quote = random.choice(QUOTES)
    st.success(quote)
else:
    st.info("Click the button to generate a random quote!")
