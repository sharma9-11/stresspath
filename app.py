import streamlit as st
import pandas as pd
from pyvis.network import Network
import streamlit.components.v1 as components
import os

st.set_page_config(page_title="Stress-Path Prototype", layout="wide")

st.title("🌱 Stress-Path: Metabolic Mapper")
st.markdown("### Upload your Stress Dataset (CSV)")

# Sidebar for thresholding
st.sidebar.header("Settings")
# Note: Using VIP since your chickpea data uses VIP instead of p_value
vip_threshold = st.sidebar.slider("VIP Threshold", 0.0, 2.0, 1.0, step=0.1)

uploaded_file = st.file_uploader("Choose a file", type="csv")

if uploaded_file is not None:
    data = pd.read_csv(uploaded_file)
    st.write("### Data Preview")
    st.dataframe(data.head())
    
    # Filter based on VIP from your chickpea file
    significant_genes = data[data['VIP'] > vip_threshold]
    
    st.success(f"Found {len(significant_genes)} significant metabolic changes!")
    st.write("### Significant Metabolic Switches")
    st.dataframe(significant_genes[['Compounds', 'Class I', 'VIP']])

    # --- EVERYTHING BELOW IS NOW INSIDE THE 'IF' BLOCK ---
    st.write("### Interactive Stress-Response Network")
    st.info("This map shows how significant metabolites are connected within the cellular system.")

    # Create the Network object
    net = Network(height='500px', width='100%', bgcolor='#ffffff', font_color='black')

    # Add nodes from the filtered data
    for index, row in significant_genes.iterrows():
        node_color = '#2ecc71' if row['VIP'] > 1.2 else '#abebc6'
        net.add_node(row['Compounds'], label=row['Compounds'], title=f"Class: {row['Class I']}", color=node_color)

    # Create connections
    nodes = significant_genes['Compounds'].tolist()
    for i in range(len(nodes) - 1):
        net.add_edge(nodes[i], nodes[i+1])

    # Save and Render
    path = "html_files"
    if not os.path.exists(path):
        os.makedirs(path)

    net.save_graph(f"{path}/network.html")
    with open(f"{path}/network.html", 'r', encoding='utf-8') as f:
        html_data = f.read()
        components.html(html_data, height=550)

else:
    st.info("Awaiting CSV upload. Please upload the metabolite_data.csv file.")