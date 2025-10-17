import subprocess

def enhance_video(input_path, watermark_text=""):
    output_path = input_path.replace(".mp4", "_hd.mp4")
    if watermark_text:
        cmd = [
            "ffmpeg", "-i", input_path,
            "-vf",
            f"scale=1280:720,drawtext=text='{watermark_text}':fontcolor=white@0.15:fontsize=48:x=(w-text_w)/2:y=(h-text_h)/2",
            "-c:a", "copy", output_path
        ]
    else:
        cmd = ["ffmpeg", "-i", input_path, "-vf", "scale=1280:720", "-c:a", "copy", output_path]
    subprocess.run(cmd)
    return output_path
