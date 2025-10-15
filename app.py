# app.py
import streamlit as st
from pathlib import Path

st.title("🚀 Lunar Lander Learning Viewer")
st.write("学習レベルを選ぶと、その学習段階のロケット着陸が再生されます。")

levels = [1,10,100,1000,10000,100000]
choice = st.selectbox("学習レベルを選択", levels)

gif_path = Path(f"videos/{choice}.gif")
if gif_path.exists():
    st.image(str(gif_path))
else:
    st.warning("そのレベルの動画がまだ生成されていません。先に動画を作成してください（play_and_make_gif.py）。")
