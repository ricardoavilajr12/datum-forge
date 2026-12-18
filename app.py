import tempfile
from pathlib import Path
import streamlit as st
from design import design

st.set_page_config(page_title="Datum Forge", layout="centered")
st.title("Datum Forge")
st.caption("01 / Aluminum plate · 120 × 80 × 6 mm")
st.write("Remove at least 20% of the mass. Keep four fixed mounts and 4 mm of clearance.")
live = st.toggle("Use dsh with local Ollama", value=False)
model = st.text_input("Installed model name") if live else None
brief = st.text_area("Design request", "Use two equal holes symmetric about x=60.", disabled=not live)
if st.button("Generate" if live else "Run scripted replay", type="primary"):
    if live and not model.strip():
        st.stop()
    with st.spinner("Checking proposals…"), tempfile.TemporaryDirectory() as folder:
        st.session_state.run = (model, brief, *design(model, brief, folder))
        if st.session_state.run[2]:
            st.session_state.raster = Path(folder, "section.pgm").read_bytes()
if "run" in st.session_state:
    source, request, part, log = st.session_state.run
    st.caption((source or "Scripted replay") + " · " + request)
    if part:
        st.image(part["svg"])
        st.download_button("CUDA cross-section", st.session_state.raster, "section.pgm")
        st.write(f"{part['mass_g']:.1f} g remaining · {part['removed_percent']:.1f}% lighter")
        st.download_button("Download OpenSCAD", part["scad"], "plate.scad")
    else:
        st.error("No valid design after three attempts.")
    st.subheader("Proposal history")
    for entry in log:
        st.code(entry["proposal"], language="json")
        st.write(entry["feedback"] or "Passed geometric checks")
