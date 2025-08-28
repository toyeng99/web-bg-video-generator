from rembg import remove
from PIL import Image
from moviepy.editor import ImageClip
import io

def remove_bg_and_compose(fg_path, bg_path, out_path, aspect_ratio='16:9', image_resolution=1080):
    with open(fg_path, 'rb') as f:
        input_bytes = f.read()
    result = remove(input_bytes)
    fg = Image.open(io.BytesIO(result)).convert('RGBA')
    bg = Image.open(bg_path).convert('RGBA')

    w = image_resolution
    h = int(w * int(aspect_ratio.split(':')[1]) / int(aspect_ratio.split(':')[0]))
    bg = bg.resize((w,h))
    fg = fg.resize((w, h), Image.LANCZOS)

    composed = Image.alpha_composite(bg, fg)
    composed.save(out_path)

def image_to_video(in_image_path, out_video_path, motion_preset='kenburns', duration=4.0, video_resolution=1080, lang='en'):
    img = Image.open(in_image_path).convert('RGB')
    w = video_resolution
    h = int(w * 9 / 16)
    img = img.resize((w,h))
    clip = ImageClip(img).set_duration(duration)

    # simple zoom/pan effect placeholder
    animated = clip
    animated.write_videofile(out_video_path, fps=24, codec='libx264')
