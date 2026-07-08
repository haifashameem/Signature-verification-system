import streamlit as st
import os
import torch
import torch.nn.functional as F

from src.database import init_db, store_user_embedding, fetch_user_embedding
from src.verification_engine import extract_embedding

init_db()

st.set_page_config(page_title="Biometric Security Node", page_icon="🛡️", layout="centered")
st.title("🛡️ Biometric Security Hub")
st.write("Register identity profiles or verify current user authenticity through cryptographic vector mapping.")

tab1, tab2 = st.tabs(["📝 Profile Registration", "🔑 Portal Gateway Auth"])

with tab1:
    st.header("Create Biometric User Identity")
    reg_userid = st.text_input("Assign Target User ID", placeholder="e.g., 12345", key="reg_user")
    reg_username = st.text_input("Assign Username", placeholder="eg. harry_potter", key="reg_name")
    reg_file = st.file_uploader("Upload Master Reference Signature Image", type=["png", "jpg", "jpeg"], key="reg_file")
    
    if reg_file is not None:
        st.image(reg_file, caption="Master Target Core Vector Preview", width=300)
        
    if st.button("Finalize System Registration", type="primary"):
        if not reg_userid.strip() or not reg_username.strip():
            st.error("Registration failed: Fields cannot be empty.")
        elif reg_file is None:
            st.error("Registration failed: Master reference file missing.")
        else:
            with st.spinner("Extracting neural structures and committing to database storage..."):
                try:
                    os.makedirs("temp_uploads", exist_ok=True)
                    temp_path = os.path.join("temp_uploads", "reg_" + reg_file.name)
                    with open(temp_path, "wb") as f:
                        f.write(reg_file.getbuffer())
                    
                    # 1. Run AI Extraction
                    embedding = extract_embedding(temp_path)
                    os.remove(temp_path)
                    
                    # 2. Write to SQLite
                    success, message = store_user_embedding(reg_userid, reg_username, embedding)
                    
                    if success:
                        st.success(f"🎉 {message} Username '{reg_username}' profile successfully protected.")
                    else:
                        st.error(message)
                except Exception as e:
                    st.error(f"Execution Error: {e}")


with tab2:
    st.header("Biometric Gateway Access")
    auth_userid = st.text_input("Enter Target User ID", placeholder="e.g., 12345", key="auth_user")
    auth_file = st.file_uploader("Provide Live Verification Signature Attempt", type=["png", "jpg", "jpeg"], key="auth_file")
    
    threshold = st.slider("Required Verification Strictness Target", 0.50, 0.99, 0.80, 0.01)
    
    if auth_file is not None:
        st.image(auth_file, caption="Live Login Verification Attempt Check", width=300)
        
    if st.button("Authorize Portal Entry"):
        if not auth_userid.strip() or auth_file is None:
            st.error("Please supply both your unique registration ID handle and a signature verification file.")
        else:
            with st.spinner("Checking biometric records..."):
                saved_embedding_list = fetch_user_embedding(auth_userid)
                
                if saved_embedding_list is None:
                    st.error(f"Access Denied: No biometric record found matching profile key '{auth_userid}'.")
                else:
                    try:
                        # Rebuild standard torch tensors out of our saved raw lists
                        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
                        ref_tensor = torch.tensor(saved_embedding_list).unsqueeze(0).to(device)
                        
                        # Process the newly uploaded live attempt file
                        os.makedirs("temp_uploads", exist_ok=True)
                        temp_auth_path = os.path.join("temp_uploads", "auth_" + auth_file.name)
                        with open(temp_auth_path, "wb") as f:
                            f.write(auth_file.getbuffer())
                            
                        query_tensor = extract_embedding(temp_auth_path)
                        os.remove(temp_auth_path)
                        
                        # 2. Mathematical vector comparison
                        similarity = F.cosine_similarity(ref_tensor, query_tensor).item()
                        
                        st.metric("Computed Profile Structural Agreement Match Score", f"{similarity:.4f}")
                        
                        if similarity >= threshold:
                            st.success(f"🔓 **ACCESS GRANTED:** Welcome back, {auth_userid}! Identity verification valid.")
                            st.toast("It's a Match!", icon="🎉")
                        else:
                            st.error("🚨 **ACCESS DENIED:** Biometric profile layout validation failed.")
                    except Exception as e:
                        st.error(f"Verification processing engine fault: {e}")