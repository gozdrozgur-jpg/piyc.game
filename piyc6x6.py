# -*- coding: utf-8 -*-
"""
Created on Thu May 14 09:46:24 2026

@author: User
"""

import streamlit as st
import numpy as np

# Sayfa Yapılandırması ve Modern Tema
st.set_page_config(page_title="PIYC Elite 6x6", layout="centered")

st.markdown("""
    <style>
    .main { background-color: #0e1117; }
    .stButton>button {
        height: 75px; width: 100%; font-size: 24px; font-weight: bold;
        border-radius: 10px; background-color: #262730; color: white;
        border: 1px solid #444; transition: 0.3s;
    }
    .stButton>button:hover { border-color: #FF4B4B; color: #FF4B4B; }
    .status-box {
        padding: 20px; border-radius: 10px; background-color: #1e1e1e;
        text-align: center; border: 1px solid #333; margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

# 1. Oyun Hafızası (Session State)
if 'board' not in st.session_state:
    st.session_state.board = np.zeros((6, 6), dtype=int)
    st.session_state.turn = 1
    st.session_state.game_over = False
    st.session_state.winner = None

# 2. Mantık Fonksiyonları
def check_move(board, row, col, val):
    if val in board[row, :] or val in board[:, col]:
        return False
    return True

def can_move_anywhere(board, current_player):
    for r in range(6):
        for c in range(6):
            if board[r, c] == 0:
                for v in range(1, 7):
                    if check_move(board, r, c, v):
                        return True
    return False

# 3. Başlık ve Durum Paneli
st.title("🔢 PIYC: Elite 6x6")

if not st.session_state.game_over:
    st.markdown(f"""
        <div class="status-box">
            <h3 style='margin:0; color:#FF4B4B;'>Sıradaki: Oyuncu {st.session_state.turn}</h3>
            <p style='margin:5px 0 0 0; color:#aaa;'>Hamleni yap ve rakibini kilitle!</p>
        </div>
    """, unsafe_allow_html=True)
else:
    st.balloons()
    st.markdown(f"""
        <div class="status-box" style="border-color: #00ff00;">
            <h2 style='margin:0; color:#00ff00;'>🏆 OYUN BİTTİ</h2>
            <p style='font-size:20px;'>Kazanan: <b>Oyuncu {st.session_state.winner}</b></p>
        </div>
    """, unsafe_allow_html=True)

# 4. Kontrol Paneli
selected_num = st.segmented_control("Koymak istediğin rakamı seç:", [1, 2, 3, 4, 5, 6], default=1)

# 5. Oyun Tahtası (6x6 Izgara)
for r in range(6):
    cols = st.columns(6)
    for c in range(6):
        with cols[c]:
            val = st.session_state.board[r, c]
            label = str(int(val)) if val != 0 else " "
            
            if st.button(label, key=f"btn_{r}_{c}", disabled=st.session_state.game_over):
                if val != 0:
                    st.toast("Bu kare dolu!", icon="🚫")
                else:
                    if check_move(st.session_state.board, r, c, selected_num):
                        # Hamle Yap
                        st.session_state.board[r, c] = selected_num
                        
                        # Sıradaki oyuncu için hamle kaldı mı?
                        next_player = 2 if st.session_state.turn == 1 else 1
                        if not can_move_anywhere(st.session_state.board, next_player):
                            st.session_state.game_over = True
                            st.session_state.winner = st.session_state.turn
                        else:
                            st.session_state.turn = next_player
                        st.rerun()
                    else:
                        st.error(f"{selected_num} rakamı bu satır/sütunda var!", icon="❌")

# 6. Sidebar (Bilgi ve Reset)
with st.sidebar:
    st.header("PIYC Sistem Verileri")
    st.write("**Mod:** 6x6 Classic")
    st.write("**Denge:** %48 - %52 (Handikapsız)")
    st.markdown("---")
    if st.button("🔄 Yeni Maç Başlat"):
        for key in list(st.session_state.keys()):
            del st.session_state[key]
        st.rerun()
    st.markdown("---")
    st.info("Kural: Aynı satır veya sütuna aynı rakamı koyamazsın. Son hamleyi yapan kazanır.")