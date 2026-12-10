import streamlit as st
from style import page_style, footer
import pandas as pd
from persist import load_widget_state, persist
from views.utils import get_sample_dataframe
from style import define_layout
# st.cache_data.clear()
# st.cache_resource.clear()

# --- PAGE SETUP ----

st.set_page_config(
        page_title='GBM',
        page_icon= "./logo/gbm_ribbon.png",
        initial_sidebar_state="expanded",
        # layout="wide"
)

define_layout(max_width='80%', padding_top='2rem', padding_right='0rem', padding_left='0rem', padding_bottom='0rem')

# ---- start main ---

load_widget_state()

df_sample = get_sample_dataframe('./data/dataset.csv')
st.session_state['df_sample'] = df_sample
persist("sample_id")


samples_ren = ['Ren_GBM2', 'Ren_GBM3', 'Ren_GBM51']
samples_son = ['SNU16B', 'SNU18A', 'SNU18Afrozen', 'SNU18B', 'SNU21Afrozen', 'SNU21B', 'SNU21Dfrozen', 'SNU24A', 'SNU24B', 'SNU25A', 'SNU25B', 'SNU27A', 'SNU27B', 'SNU43A', 'SNU51A', 'SNU51B']
if "samples_ren" not in st.session_state:
    st.session_state.samples_ren = samples_ren

if "samples_son" not in st.session_state:
    st.session_state.samples_son = samples_son

emoji = "🔹"                                       # top-level items only

# --- PAGES ---

home_page = st.Page(
    page = "views/home.py",
    title = "Home",
    icon = emoji,
    default= True,
)

datasets_page = st.Page(
    page = "views/dataset.py",
    title = "Dataset Explorer",
    icon = emoji
)

metaprogram_page = st.Page(
    page = "views/metaprogram.py",
    title = "Sample Explorer",
)

metaprogram_feature_page = st.Page(
    page = "views/metaprogram_feature.py",
    title = "Metaprogram-Associated Features",
)

mp_specific_page = st.Page(
    page = "views/metaprogram_centric.py",
    title = "Metaprogram-Centric Comparison",
)

drug2cell_page = st.Page(
    page = "views/drug2cell.py",
    title = "Drug2Cell Score Maps",
)

discovery_correlation_page = st.Page(
    page = "views/correlation_discovery.py",
    title = "Regulatory Explorer — Discovery Cohort",
)

validation_correlation_page = st.Page(
    page = "views/correlation_validation.py",
    title = "Regulatory Explorer — Validation Cohort",
)

comb_correlation_page = st.Page(
    page = "views/correlation_comb.py",
    title = "Regulatory Explorer — Combined Cohorts",
)

gene_page = st.Page(
    page = "views/spatial_gene.py",
    title = "Gene Expression Maps",
)

s_tf_page = st.Page(
    page = "views/spatial_tf.py",
    title = "TF Activity Maps",
)

s_pathway_page = st.Page(
    page = "views/spatial_pathway.py",
    title = "Pathway Activity Maps",
)

contact_page = st.Page(
    page = "views/contact.py",
    title = "Contact us",
)

citation_page = st.Page(
    page = "views/citation.py",
    title = "Citation",
)


# -- KEEP SIDEBAR ALWAYS OPEN --
st.markdown(
    """
    <style>
    /* hide the button that collapses the sidebar */
    [data-testid="stSidebarCollapseButton"],
    section[data-testid="stSidebar"] [data-testid="stSidebarHeader"] button {
        display: none !important;
    }

    /* section headers: same left padding as the page links, so icons line up */
    .menu-header {
        display: flex;
        align-items: center;
        gap: 0.5rem;
        padding: 0 0.5rem 0.35rem 0.5rem;   /* 1st value = space above, 3rd value = space below */
        margin: 0;
    }

    /* tighter spacing between second-level pages */
    [class*="st-key-menu_sub_"] {
        gap: 0.5rem !important;
    }

    /* same font for all five top-level items */
    .menu-header,
    .st-key-menu_top [data-testid="stPageLink-NavLink"] p,
    .st-key-menu_top [data-testid="stPageLink-NavLink"] span {
        font-size: 1rem !important;
        font-weight: 600 !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


# -- NAVIGATION --

pg = st.navigation(
    [
        home_page, datasets_page,
        metaprogram_page, gene_page, s_tf_page, s_pathway_page, drug2cell_page, metaprogram_feature_page,
        mp_specific_page, discovery_correlation_page, validation_correlation_page, comb_correlation_page,
        citation_page, contact_page,
    ],
    position="hidden",
)


def menu_section(title, pages):
    st.markdown(f'<div class="menu-header"><span>{emoji}</span><span>{title}</span></div>',
                unsafe_allow_html=True)
    _, col = st.columns([0.08, 0.92])        # indent the second level
    key = "menu_sub_" + "".join(c for c in title.lower() if c.isalnum())
    with col, st.container(key=key):          # key lets the CSS tighten spacing
        for p in pages:
            st.page_link(p)                   # no icon on second-level pages


with st.sidebar:
    with st.container(key="menu_top"):     # key lets the CSS style these two links
        st.page_link(home_page, label="Home", icon=emoji)
        st.page_link(datasets_page, label="Dataset Explorer", icon=emoji)

    menu_section("Analysis of Individual Samples",
                 [metaprogram_page, gene_page, s_tf_page, s_pathway_page, drug2cell_page, metaprogram_feature_page])
    menu_section("Comparison Across Samples",
                 [mp_specific_page, discovery_correlation_page, validation_correlation_page, comb_correlation_page])
    menu_section("Resources",
                 [citation_page, contact_page])


# -- RUN NAVIGATION --
pg.run()


# -- SHARED ON ALL PAGES --
st.markdown(footer, unsafe_allow_html=True)
