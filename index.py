import streamlit as st
from PIL import Image
from utils.imageProcessor import couper, imageRGB
import matplotlib.pyplot as plt
import numpy as np
import math
import pandas as pd


st.set_page_config("Image analyse", None, layout="wide")
st.sidebar.write("Charger une image ici : ")
st.title("Analyse Image")

image = st.sidebar.file_uploader(
    "charger une image",
    type=["PNG", "JPG", "JPEG", "jpeg", "jpg", "png", "webp"]
)
if not image:
    st.warning("Ouvrez la sidebar pour charger l'image en cliquant sur >> en haut à gauche")
if image:
    try:
        img = Image.open(image)
        img_copy = img.copy()
        
        w, h = img.size
        
        val_h = 0
        val_w = 0
        
        if w >= 400:
            val_w =400
        else:
            val_w = 10
            
        if h >= 400:
            val_h = 400
        else: 
            val_h = 10
        
        col_p_1, col_p_2 = st.columns(2, gap="medium")
        
        col_p_1.write("Séléction d'une partie de l'image")
        with col_p_1.container():
            width = st.number_input(max_value=w, min_value=0, value=val_w, label="Largeur")
            height = st.number_input(max_value=h, min_value=0, value=val_h, label="Longueur")
            centre_x = st.number_input(value=w//2, min_value=0, max_value=w, label="centre_X")
            centre_y = st.number_input(value=h//2, min_value=0, max_value=w, label="centre_Y")
        if width or height or centre_x or centre_y:
            with col_p_2.container():
                with st.spinner("Processing..."):
                    img_cropped = couper(width, height, centre_x, centre_y, img, img_copy)
                    
                    r, g, b = imageRGB(img_cropped)
                    
                    col1, col2, col3 = st.columns(3)
                    col1.image(img)
                    col2.image(img_copy)
                    col3.image(img_cropped)
                    
                    col_im_1, col_im_2, col_im_3 = st.columns(3)
                    
                    # Rouge
                    
                    
                    fig1, ax1 = plt.subplots()   
                    ax1.imshow(r, cmap='Reds')
                    ax1.axis('off')
                    
                    mean_reds = math.ceil(float(np.array(r).mean())) 
                    
                    with col_im_1.container():
                        st.title("R")
                        st.pyplot(fig1)
                        st.write(f"La moyenne est de {mean_reds}")
                    
                # Green
                
                    
                    fig2, ax2 = plt.subplots()   
                    ax2.imshow(g, cmap='Greens')
                    ax2.axis('off')
                    
                    mean_g = math.ceil(float(np.array(g).mean()))
                    
                
                    with col_im_2.container():
                        st.title("G")
                        st.pyplot(fig2)
                        st.write(f"La moyenne est de {mean_g}")
                # Blues
                    
                    
                    fig3, ax3 = plt.subplots()   
                    ax3.imshow(b, cmap='Blues') 
                    ax3.axis('off')
                    
                    mean_b = math.ceil(float(np.array(b).mean()))
                    st.write("rgb")
                    st.code(f"RGB({mean_reds}, {mean_g}, {mean_b})")
                    st.write("Dataframe rgb")
                    st.dataframe(pd.DataFrame({
                        "R" : np.array([mean_reds]),
                        "G" : np.array([mean_g]),
                        "B" : np.array([mean_b])
                    }))
                    
                    with col_im_3.container():
                        st.title("B")
                        st.pyplot(fig3)
                        st.write(f"La moyenne est de {mean_b}")
                    
                    st.sidebar.write("Couleur resultante")
                    
                    res = Image.new("RGB", (200,200), (mean_reds, mean_g, mean_b))
                    st.sidebar.image(res)
                    r_arr = np.array(r).flatten()
                    g_arr = np.array(g).flatten()
                    b_arr = np.array(b).flatten()

                    df = pd.DataFrame({
                        "Rouge": np.bincount(r_arr, minlength=256),
                        "Vert": np.bincount(g_arr, minlength=256),
                        "Bleu": np.bincount(b_arr, minlength=256),
                    })

                    st.bar_chart(df)
                    
    except Exception as e:
        st.warning("L'image doit faire au moins la taille 10X10")       
