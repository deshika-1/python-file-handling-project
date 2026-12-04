"""
File Manager Studio
A clean Streamlit UI wrapped around a simple CRUD file-handling toolkit.
Run with:  streamlit run app.py
"""

import os
import time
from pathlib import Path
from datetime import datetime

import streamlit as st

# --------------------------------------------------------------------------
# Page config
# --------------------------------------------------------------------------
st.set_page_config(
    page_title="File Manager Studio",
    page_icon="🗂️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# --------------------------------------------------------------------------
# Styling
# --------------------------------------------------------------------------
st.markdown(
    """
    <style>
        .main > div {
            padding-top: 1.5rem;
        }
        .hero {
            background: linear-gradient(135deg, #6a5cf0 0%, #8f6ff7 45%, #b388ff 100%);
            padding: 2.1rem 2.4rem;
            border-radius: 18px;
            color: white;
            margin-bottom: 1.6rem;
            box-shadow: 0 10px 30px rgba(106, 92, 240, 0.25);
        }
        .hero h1 {
            margin: 0 0 0.3rem 0;
            font-size: 2.1rem;
            font-weight: 800;
        }
        .hero p {
            margin: 0;
            opacity: 0.92;
            font-size: 1.02rem;
        }
        .op-card {
            background: var(--background-color, #ffffff);
            border: 1px solid rgba(120, 120, 150, 0.15);
            border-radius: 14px;
            padding: 1.3rem 1.4rem 1.1rem 1.4rem;
            box-shadow: 0 2px 10px rgba(0,0,0,0.04);
        }
        .file-row {
            display: flex;
            justify-content: space-between;
            padding: 0.45rem 0.6rem;
            border-radius: 8px;
            font-size: 0.88rem;
            margin-bottom: 0.25rem;
        }
        .file-row:nth-child(odd) {
            background: rgba(120, 100, 240, 0.06);
        }
        .stTabs [data-baseweb="tab-list"] {
            gap: 6px;
        }
        .stTabs [data-baseweb="tab"] {
            height: 44px;
            border-radius: 10px 10px 0 0;
            padding: 0 18px;
            font-weight: 600;
        }
        footer {visibility: hidden;}
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# Hero header
# --------------------------------------------------------------------------
st.markdown(
    """
    <div class="hero">
        <h1>🗂️ File Manager Studio</h1>
        <p>Create, read, update and delete files from a single clean dashboard — a UI layer over a classic Python CRUD script.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------------------------------
# Working directory (sandboxed so the app never touches random paths)
# --------------------------------------------------------------------------
DEFAULT_DIR = "file_manager_data"

if "work_dir" not in st.session_state:
    st.session_state.work_dir = DEFAULT_DIR

with st.sidebar:
    st.markdown("### ⚙️ Workspace")
    work_dir_input = st.text_input("Working folder", value=st.session_state.work_dir)
    st.session_state.work_dir = work_dir_input or DEFAULT_DIR

    work_path = Path(st.session_state.work_dir)
    work_path.mkdir(parents=True, exist_ok=True)

    st.markdown("---")
    st.markdown("### 📁 Files in workspace")

    files = sorted([p for p in work_path.iterdir() if p.is_file()])

    if not files:
        st.caption("No files yet. Create one from the **Create** tab.")
    else:
        for f in files:
            size = f.stat().st_size
            size_str = f"{size} B" if size < 1024 else f"{size/1024:.1f} KB"
            st.markdown(
                f"<div class='file-row'><span>📄 {f.name}</span>"
                f"<span style='opacity:0.6'>{size_str}</span></div>",
                unsafe_allow_html=True,
            )

    st.markdown("---")
    st.metric("Total files", len(files))
    if st.button("🔄 Refresh", use_container_width=True):
        st.rerun()


def list_filenames():
    work_path = Path(st.session_state.work_dir)
    return sorted([p.name for p in work_path.iterdir() if p.is_file()])


def full_path(name: str) -> Path:
    return Path(st.session_state.work_dir) / name


# --------------------------------------------------------------------------
# Tabs: Create / Read / Update / Delete
# --------------------------------------------------------------------------
tab_create, tab_read, tab_update, tab_delete = st.tabs(
    ["✨ Create", "📖 Read", "✏️ Update", "🗑️ Delete"]
)

# ---------------- CREATE ----------------
with tab_create:
    st.markdown("<div class='op-card'>", unsafe_allow_html=True)
    st.subheader("Create a new file")
    col1, col2 = st.columns([1, 2])
    with col1:
        new_name = st.text_input("File name", placeholder="notes.txt", key="create_name")
    with col2:
        pass
    new_content = st.text_area("File content", height=180, placeholder="Type what you want to write...")

    if st.button("Create File", type="primary"):
        if not new_name.strip():
            st.error("Please enter a file name.")
        else:
            target = full_path(new_name.strip())
            if target.exists():
                st.error(f"A file named **{new_name}** already exists.")
            else:
                try:
                    target.write_text(new_content)
                    st.success(f"File **{new_name}** created successfully.")
                    st.balloons()
                    time.sleep(0.6)
                    st.rerun()
                except Exception as err:
                    st.error(f"An error occurred: {err}")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- READ ----------------
with tab_read:
    st.markdown("<div class='op-card'>", unsafe_allow_html=True)
    st.subheader("Read a file")
    names = list_filenames()
    if not names:
        st.info("No files in the workspace yet.")
    else:
        chosen = st.selectbox("Choose a file", names, key="read_choice")
        if st.button("Read File"):
            try:
                content = full_path(chosen).read_text()
                st.code(content if content.strip() else "(file is empty)", language=None)
                meta = full_path(chosen).stat()
                st.caption(
                    f"Size: {meta.st_size} bytes · Last modified: "
                    f"{datetime.fromtimestamp(meta.st_mtime).strftime('%Y-%m-%d %H:%M:%S')}"
                )
            except Exception as err:
                st.error(f"An error occurred: {err}")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- UPDATE ----------------
with tab_update:
    st.markdown("<div class='op-card'>", unsafe_allow_html=True)
    st.subheader("Update a file")
    names = list_filenames()
    if not names:
        st.info("No files in the workspace yet.")
    else:
        target_name = st.selectbox("Choose a file", names, key="update_choice")
        operation = st.radio(
            "Operation",
            ["Rename", "Append content", "Overwrite content"],
            horizontal=True,
        )

        if operation == "Rename":
            new_file_name = st.text_input("New file name", key="rename_input")
            if st.button("Rename"):
                if not new_file_name.strip():
                    st.error("Please enter a new name.")
                else:
                    new_path = full_path(new_file_name.strip())
                    if new_path.exists():
                        st.error("A file with that name already exists.")
                    else:
                        try:
                            full_path(target_name).rename(new_path)
                            st.success(f"Renamed **{target_name}** → **{new_file_name}**")
                            time.sleep(0.6)
                            st.rerun()
                        except Exception as err:
                            st.error(f"An error occurred: {err}")

        elif operation == "Append content":
            append_text = st.text_area("Text to append", height=140, key="append_text")
            if st.button("Append"):
                try:
                    with open(full_path(target_name), "a") as f:
                        f.write("\n" + append_text)
                    st.success(f"Content appended to **{target_name}**.")
                    time.sleep(0.6)
                    st.rerun()
                except Exception as err:
                    st.error(f"An error occurred: {err}")

        else:  # Overwrite
            overwrite_text = st.text_area("New content (replaces the file)", height=140, key="overwrite_text")
            confirm_overwrite = st.checkbox("I understand this replaces the existing content.")
            if st.button("Overwrite", disabled=not confirm_overwrite):
                try:
                    full_path(target_name).write_text(overwrite_text)
                    st.success(f"**{target_name}** overwritten successfully.")
                    time.sleep(0.6)
                    st.rerun()
                except Exception as err:
                    st.error(f"An error occurred: {err}")
    st.markdown("</div>", unsafe_allow_html=True)

# ---------------- DELETE ----------------
with tab_delete:
    st.markdown("<div class='op-card'>", unsafe_allow_html=True)
    st.subheader("Delete a file")
    names = list_filenames()
    if not names:
        st.info("No files in the workspace yet.")
    else:
        del_choice = st.selectbox("Choose a file", names, key="delete_choice")
        confirm_delete = st.checkbox(f"I confirm I want to permanently delete '{del_choice}'")
        if st.button("Delete File", type="primary", disabled=not confirm_delete):
            try:
                full_path(del_choice).unlink()
                st.success(f"**{del_choice}** deleted successfully.")
                time.sleep(0.6)
                st.rerun()
            except Exception as err:
                st.error(f"An error occurred: {err}")
    st.markdown("</div>", unsafe_allow_html=True)

# --------------------------------------------------------------------------
# Footer
# --------------------------------------------------------------------------
st.markdown("---")
st.caption("Built with Python & Streamlit · Create · Read · Update · Delete, all from one dashboard.")