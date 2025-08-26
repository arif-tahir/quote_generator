import streamlit as st
import random

# List of sample quotes
QUOTES = [
    "The best way to get started is to quit talking and begin doing. – Walt Disney",
    "Don’t let yesterday take up too much of today. – Will Rogers",
    "It’s not whether you get knocked down, it’s whether you get up. – Vince Lombardi",
    "If you are working on something exciting, it will keep you motivated. – Steve Jobs",
    "Success is not in what you have, but who you are. – Bo Bennett",
    "The harder you work for something, the greater you’ll feel when you achieve it.",
    "Dream bigger. Do bigger.",
    "Don’t stop when you’re tired. Stop when you’re done.",
    "Great things never come from comfort zones.",
    "Push yourself, because no one else is going to do it for you."
]

# Streamlit app layout
st.set_page_config(page_title="Random Quote Generator", page_icon="💡", layout="centered")

st.title("💡 Random Quote Generator")
st.write("Click the button below to get an inspiring random quote!")

if st.button("✨ Generate Quote"):
    quote = random.choice(QUOTES)
    st.success(quote)
