import streamlit as st
from prompt_templates import create_prompt
from generator import generate_content

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="Automated Copywriting & Tone Transformer",
    page_icon="✍️",
    layout="centered"
)

# --------------------------------
# Application Title
# --------------------------------

st.title("✍️ Automated Copywriting & Tone Transformer")

st.write(
    "Generate marketing content for different platforms "
    "using AI. Choose your product, platform, and preferred tone."
)

st.divider()

# --------------------------------
# Product Details
# --------------------------------

st.subheader("1. Product Information")

product_name = st.text_input(
    "Product Name",
    placeholder="Example: Smart Watch"
)

description = st.text_area(
    "Product Description",
    placeholder="Enter the features and benefits of your product..."
)

# --------------------------------
# Platform Selection
# --------------------------------

st.subheader("2. Select Platform")

platform = st.selectbox(
    "Choose your target platform",
    ["LinkedIn", "Instagram", "Email"]
)

# --------------------------------
# Tone Selection
# --------------------------------

st.subheader("3. Select Writing Tone")

tone = st.selectbox(
    "Choose your preferred tone",
    [
        "Professional",
        "Friendly",
        "Persuasive",
        "Creative",
        "Formal",
        "Casual",
        "Engaging"
    ]
)

# --------------------------------
# Model Parameters
# --------------------------------

st.subheader("4. Model Configuration")

temperature = st.slider(
    "Temperature",
    min_value=0.0,
    max_value=1.0,
    value=0.7,
    step=0.1,
    help="Controls creativity in the generated content."
)

top_p = st.slider(
    "Top-P",
    min_value=0.0,
    max_value=1.0,
    value=0.9,
    step=0.1,
    help="Controls the range of possible words selected by the model."
)

st.divider()

# --------------------------------
# Generate Marketing Content
# --------------------------------

if st.button("✨ Generate Marketing Content", use_container_width=True):

    if not product_name.strip():
        st.warning("Please enter the product name.")

    elif not description.strip():
        st.warning("Please enter the product description.")

    else:
        try:
            # Create dynamic prompt
            prompt = create_prompt(
                product_name,
                description,
                platform,
                tone
            )

            # Generate content
            with st.spinner("Generating marketing content..."):
                result = generate_content(
                    prompt,
                    temperature=temperature,
                    top_p=top_p
                )

            # Display result
            st.success("Marketing content generated successfully!")

            st.subheader("5. Generated Marketing Content")

            st.markdown(result)

            # Download generated content
            st.download_button(
                label="📥 Download Content",
                data=result,
                file_name="marketing_content.txt",
                mime="text/plain",
                use_container_width=True
            )

        except Exception as e:
            st.error(
                "Unable to generate content right now. "
                "Please try again after a short time."
            )

            st.caption(f"Technical details: {e}")

# --------------------------------
# Footer
# --------------------------------

st.divider()

st.caption(
    "Powered by Google Gemini API | "
    "Automated Copywriting & Tone Transformer"
)