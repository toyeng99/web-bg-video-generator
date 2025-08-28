import streamlit as st
from utils import remove_bg_and_compose, image_to_video
import tempfile, os, uuid

st.set_page_config(page_title="BG & Video Generator", layout="wide")

st.title("🖼️ Background & Video Generator")

# Upload dua gambar
fg_file = st.file_uploader("Upload Foreground Image", type=["png","jpg","jpeg"])
bg_file = st.file_uploader("Upload Background Image", type=["png","jpg","jpeg"])

aspect = st.selectbox("Aspect Ratio", ["16:9","4:3","1:1","9:16"])
img_res = st.selectbox("Image Resolution", [720,1080,1440,2160])

if fg_file and bg_file and st.button("🔄 Replace Background"):
    with tempfile.TemporaryDirectory() as tmp:
        fg_path = os.path.join(tmp, f"fg_{uuid.uuid4().hex}.png")
        bg_path = os.path.join(tmp, f"bg_{uuid.uuid4().hex}.png")
        out_path = os.path.join(tmp, f"composed_{uuid.uuid4().hex}.png")
        open(fg_path,"wb").write(fg_file.read())
        open(bg_path,"wb").write(bg_file.read())
        remove_bg_and_compose(fg_path, bg_path, out_path, aspect, img_res)
        st.image(out_path, caption="Result Image")
        with open(out_path, "rb") as f:
            st.download_button("⬇️ Download Image", f, file_name="result.png")

# Image to Video
st.header("🎥 Image to Video")
img_for_video = st.file_uploader("Upload Image for Video", type=["png","jpg","jpeg"])
motion = st.selectbox("Motion Preset", ["kenburns","pan","zoom"])
lang = st.radio("Language", ["English","Indonesia"])
vid_res = st.selectbox("Video Resolution", [720,1080,1440])
duration = st.slider("Duration (sec)", 2, 10, 4)

if img_for_video and st.button("🎬 Generate Video"):
    with tempfile.TemporaryDirectory() as tmp:
        in_path = os.path.join(tmp, f"in_{uuid.uuid4().hex}.png")
        out_path = os.path.join(tmp, f"video_{uuid.uuid4().hex}.mp4")
        open(in_path,"wb").write(img_for_video.read())
        image_to_video(in_path, out_path, motion, duration, vid_res, "id" if lang=="Indonesia" else "en")
        st.video(out_path)
        with open(out_path,"rb") as f:
            st.download_button("⬇️ Download Video", f, file_name="result.mp4")
