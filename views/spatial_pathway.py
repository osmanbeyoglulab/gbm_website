import streamlit as st
from persist import persist
import pandas as pd
from views.utils import url_is_alive

st.markdown("<h2 style='text-align: center; color: black;'>Pathway Activity Maps</h1>", unsafe_allow_html=True)  
st.write("")

st.info("View spatially inferred pathway activities across glioblastoma samples using the SPAN framework. Explore how major signaling and metabolic pathways—such as hypoxia, proliferation, and immune signaling—are distributed within the tumor microenvironment. Overlay pathway maps on histology images to uncover spatial heterogeneity and identify pathway activation linked to specific malignant or non-malignant programs. Comparative violin plots let you explore pathway variation across metaprograms. Use the search box and sample selector to navigate.")

IMG_REPO = 'https://raw.githubusercontent.com/matthewlu2/gbm_small_data/main/spatial_pw_tab/'

IMG_REPO_ravi = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main/ravi_pathway'
IMG_REPO_ravi_violin = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main/ravi_pathway_violin'
IMG_REPO_ren = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main/ren_pathway'
IMG_REPO_son = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main/sonpatki_pathway'

# file = open('text_files/spatial_pw_activity_names.txt', 'r')
# list = file.read().splitlines()

pathway_list = pd.read_csv('text_files/pathway_list.csv', header=None)[0].tolist()

tabs_font_css = """
<style>
div[class*="stSelectbox"] label {
  color: purple;
}
</style>
"""
st.write(tabs_font_css, unsafe_allow_html=True)

a, b = st.columns(2)
df_sample = st.session_state.df_sample
sample_list = df_sample['Sample-ID'].values.tolist()

samples_ren = st.session_state.get("samples_ren", [])
samples_son = st.session_state.get("samples_son", [])

option = a.selectbox(
    label='Sample',
    options=sample_list,
    format_func=lambda sample: f"{sample} - validation" if sample in samples_ren + samples_son else f"{sample} - discovery",
    key=persist("sample_id")
)

# option2 = b.selectbox(
#     'Pathway',
#     (list)) 
option2 = b.selectbox(
    label='Pathway',
    options=pathway_list) 

image_na = "./logo/no_available_icon.png"

# if option not in samples_ren + samples_son:
#   image_spatial = f"{IMG_REPO_ravi}/{option2}/{option}.png"
#   a.image(image_spatial)
#   image_spatial = f"{IMG_REPO_ravi_violin}/{option2}/{option}.png"
#   b.image(image_spatial)
  
#   # # a.subheader('Spatial Plot')
#   # a.image(f'{IMG_REPO}/spatial_pw_activity/HALLMARK_{option2}/{option}.png')
#   # # b.subheader('Violin Plot')
#   # b.image(f'{IMG_REPO}/violin_pw_activity/HALLMARK_{option2}/{option}.png')
  
  
#   IMG_REPO2 = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main'
#   st.markdown("<h3 style='text-align: center; color: black;'>Pathway Activity across Metaprograms</h1>", unsafe_allow_html=True)
#   st.image(f'{IMG_REPO2}/across_metaprogram_top_pathways_per_sample/{option}.png')

# else:
#   if option in samples_ren:
#     image_spatial = f"{IMG_REPO_ren}/{option2}/{option}.png"
#   else:
#     image_spatial = f"{IMG_REPO_son}/{option2}/{option}.png"
#   _,c,_ = st.columns([1, 2, 1])
#   if url_is_alive(image_spatial):
#       c.image(image_spatial)
#   else:
#       c.image(image_na)
if option not in samples_ren + samples_son:
    c1, c2 = st.columns(2, vertical_alignment="center")
    c1.image(f"{IMG_REPO_ravi}/{option2}/{option}.png")
    c2.image(f"{IMG_REPO_ravi_violin}/{option2}/{option}.png")

    IMG_REPO2 = 'https://raw.githubusercontent.com/osmanbeyoglulab/gbm_data_v2/main'
    st.markdown("<h3 style='text-align: center; color: black;'>Pathway Activity across Metaprograms</h3>", unsafe_allow_html=True)
    st.image(f'{IMG_REPO2}/across_metaprogram_top_pathways_per_sample/{option}.png')

else:
    if option in samples_ren:
        image_spatial = f"{IMG_REPO_ren}/{option2}/{option}.png"
    else:
        image_spatial = f"{IMG_REPO_son}/{option2}/{option}.png"
    _, c, _ = st.columns([1, 2, 1])
    if url_is_alive(image_spatial):
        c.image(image_spatial)
    else:
        c.image(image_na)
