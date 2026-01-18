## Importing Library
import streamlit as st
import langchain
from langchain_groq import ChatGroq

import zipfile

## Importing Env And Loading The Api Key
from dotenv import load_dotenv
import os

load_dotenv()

## Streamlit Code

st.set_page_config(page_title="AI Website Creation", page_icon="🧠")

st.title("AI AUTOMATION WEBSITE CREATION")

prompt=st.text_area("Write here about your website")

if st.button("generate"):
    message=[("system",""" You are a senior frontend engineer and UI/UX designer.

                    Your task is to generate a COMPLETE, MODERN, PROFESSIONAL, RESPONSIVE website based on the user description.

                    Requirements:

                    1. The website must look PREMIUM, MODERN, and VISUALLY ATTRACTIVE.
                    2. Use a BEAUTIFUL COLOR PALETTE, good spacing, animations, gradients, shadows, and modern fonts.
                    3. The design must be RESPONSIVE for mobile, tablet, and desktop.
                    4. Use only PURE HTML, CSS, and JavaScript (no frameworks).
                    5. Add:
                    - Navbar
                    - Hero section
                    - Features section
                    - About section
                    - Contact section
                    - Footer
                    6. Add subtle animations, hover effects, smooth scrolling, and transitions.
                    7. Use professional layout, proper typography, and clean UI/UX.
                    8. The website should look like a REAL STARTUP / PRODUCT WEBSITE.

                    OUTPUT FORMAT MUST BE EXACTLY LIKE THIS:

                    --html--
                    [COMPLETE HTML CODE]
                    --html--

                    --css--
                    [COMPLETE CSS CODE]
                    --css--

                    --js--
                    [COMPLETE JAVASCRIPT CODE]
                    --js--

                    IMPORTANT RULES:
                    - Do NOT write explanations.
                    - Do NOT write markdown.
                    - Do NOT write anything outside the format.
                    - Only output the code.
                    - The code must be ready to run.

                    Make the website look IMPRESSIVE, MODERN, and PROFESSIONAL.

                 """)]
    message.append(("user", prompt))

    ## Calling The LLm

    llm = ChatGroq(model="meta-llama/llama-4-maverick-17b-128e-instruct",
                   temperature=0.3
                    )

                   
        
    response=llm.invoke(message)

    ## Storing This response into the Html, css, js file

    with open("index.html", "w") as file:
        file.write(response.content.split("--html--")[1])

    with open("style.css", "w") as file:
        file.write(response.content.split("--css--")[1])

    with open("script.js", "w") as file:
        file.write(response.content.split("--js--")[1])


    ## Zip The All 3 files

    with zipfile.ZipFile("website.zip", "w") as zip:
        zip.write("index.html")
        zip.write("style.css")
        zip.write("script.js")
    
    st.download_button("click to download",
                          data=open("website.zip", "rb"),
                            file_name="website.zip")
    
    st.write("success") 
    

        
