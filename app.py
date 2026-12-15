import json
from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

ROOT = Path(__file__).resolve().parent
st.set_page_config(page_title="健身饮食指南", layout="wide", initial_sidebar_state="collapsed")
st.markdown("""
<style>
header,footer,[data-testid="stToolbar"] {display:none!important}
.stMainBlockContainer {padding:0!important; max-width:none!important}
iframe[title$="fitness"] {position:fixed; inset:0; width:100%; height:100dvh!important;
 border:0; background:white; z-index:10; display:block}
</style>
""", unsafe_allow_html=True)
fitness = components.declare_component("fitness", path=str(ROOT / "ui"))
fitness(foods=json.loads((ROOT / "food.json").read_text(encoding="utf-8")), key="fitness")
