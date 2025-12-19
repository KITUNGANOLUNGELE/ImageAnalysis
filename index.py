import streamlit as st
from PIL import Image
from utils.imageProcessor import couper, imageRGB
import matplotlib.pyplot as plt
import numpy as np
import math
st.sidebar.write("Charger une image ici : ")
st.title("Analyse Image")

image = st.sidebar.file_uploader(
    "charger une image",
    type=["PNG", "JPG", "JPEG", "jpeg", "jpg", "png", "webp"]
)

if image:
    img = Image.open(image)
    img_copy = img.copy()
    
    w, h = img.size
    
    st.write("Séléction d'une partie de l'image")
    width = st.number_input(max_value=w, min_value=10, value=400, label="Largeur")
    height = st.number_input(max_value=h, min_value=10, value=400, label="Longueur")
    centre_x = st.number_input(value=w//2, min_value=0, max_value=w, label="centre_X")
    centre_y = st.number_input(value=h//2, min_value=0, max_value=w, label="centre_Y")
    if width or height or centre_x or centre_y:
        with st.spinner("Processing..."):
            img_cropped = couper(width, height, centre_x, centre_y, img, img_copy)
            
            r, g, b = imageRGB(img_cropped)
            
            col1, col2, col3 = st.columns(3)
            col1.image(img, caption="Image originale")
            col2.image(img_copy, caption="Copie")
            col3.image(img_cropped, caption="Image coupée")
            
            # Rouge
            st.title("R")
            
            fig1, ax1 = plt.subplots()   
            ax1.imshow(r, cmap='Reds')
            ax1.axis('off')
            
            mean_reds = math.ceil(float(np.array(r).mean())) 
            
            col_red_1, col_red_2, col_red_3 = st.columns(3)
            col_red_1.pyplot(fig1)
            col_red_2.write(f"La moyenne est de {mean_reds}")
            
        # Green
            st.title("G")
            
            fig2, ax2 = plt.subplots()   
            ax2.imshow(g, cmap='Greens')
            ax2.axis('off')
            
            mean_g = math.ceil(float(np.array(g).mean()))
            
            col_g_1, col_g_2, col_g_3 = st.columns(3)
            col_g_1.pyplot(fig2)
            col_g_2.write(f"La moyenne est de {mean_g}")
        # Blues
            st.title("B")
            
            fig3, ax3 = plt.subplots()   
            ax3.imshow(b, cmap='Blues')
            ax3.axis('off')
            
            mean_b = math.ceil(float(np.array(b).mean()))
            
            col_b_1, col_b_2, col_b_3 = st.columns(3)
            col_b_1.pyplot(fig3)
            col_b_2.write(f"La moyenne est de {mean_b}")
            
            st.sidebar.write("Couleur resultante")
            
            res = Image.new("RGB", (200,200), (mean_reds, mean_g, mean_b))
            st.sidebar.image(res)
