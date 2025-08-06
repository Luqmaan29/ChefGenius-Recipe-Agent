import streamlit as st
from recipe_agent import recipe_agent  # Your existing agent instance

# Custom CSS for background and styling
page_bg_img = """
<style>
body {
  background-image: url("https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=1470&q=80");
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
  background-color: #000000;
}
.stApp {
  background: rgba(0, 0, 0, 0.65);
  color: white;
  min-height: 100vh;
  padding: 2rem 4rem;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}
h1 {
  color: #FFD700;
  text-shadow: 1px 1px 3px black;
}
</style>
"""
st.markdown(page_bg_img, unsafe_allow_html=True)

# App title and description
st.title("👨‍🍳 ChefGenius – Your Smart Recipe Agent")
st.markdown("Enter your ingredients and preferences, and get personalized recipes!")

# User inputs
ingredients = st.text_area(
    "📝 Enter your ingredients:",
    placeholder="e.g., chicken breast, broccoli, garlic, rice"
)
dietary = st.text_input(
    "🥦 Dietary restrictions (optional):",
    placeholder="e.g., gluten-free, vegan"
)
time = st.slider(
    "⏱️ Max cooking time (minutes):",
    10, 120, 45
)

# Button to trigger recipe generation
if st.button("Generate Recipe 🍽️"):
    if not ingredients.strip():
        st.warning("Please enter some ingredients to get started.")
    else:
        with st.spinner("Cooking up your recipe..."):
            prompt = (
                f"I have {ingredients}. "
                f"I want a healthy recipe that takes less than {time} minutes. "
            )
            if dietary:
                prompt += f"My dietary restriction is: {dietary}."

            # Run the agent and collect streamed response chunks
            response_chunks = recipe_agent.run(prompt)
            full_response = ""
            for chunk in response_chunks:
                full_response += chunk.content

            # Display the recipe output with markdown formatting
            st.markdown(full_response)
