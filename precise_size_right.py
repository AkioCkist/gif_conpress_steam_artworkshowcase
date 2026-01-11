import os
import subprocess

# High Quality configuration for RIGHT SIDE
# Resolution: 103x824
# Strategy: Skip every 2nd frame (to sync with left side)
# This uses a very low lossy because the resolution is small.

# Note: Adjust INPUT_GIF if the right side comes from a different file
INPUT_GIF = "test_comp.gif" 
OUTPUT_GIF = "precise_right_high_quality.gif"

def compress_precise():
    print(f"Applying High Quality compression for RIGHT SIDE...")
    print(f"Resolution: 103x824, 25 FPS")
    
    total_frames = 120 # test_comp.gif has 120 frames
    selected_frames = [f"#{i}" for i in range(0, total_frames, 2)]
    
    cmd = [
        "gifsicle",
        "--crop", "521,0+103x824", # Crop the right side starting from 521px
        "--lossy=30",     # Very high quality (low lossy)
        "--optimize=3",
        "--colors=256",
        "--delay=4",      # 25 FPS
        INPUT_GIF,
    ]
    cmd.extend(selected_frames)
    cmd.extend(["-o", OUTPUT_GIF])

    try:
        subprocess.run(cmd, check=True, capture_output=True)
        size = os.path.getsize(OUTPUT_GIF) / (1024 * 1024)
        print(f"Success!")
        print(f"Output: {OUTPUT_GIF}")
        print(f"Size: {size:.2f} MB")
        print(f"Quality: Very High (Lossy 30)")
    except subprocess.CalledProcessError as e:
        print(f"ERROR: {e.stderr.decode() if e.stderr else 'Unknown error'}")

if __name__ == "__main__":
    compress_precise()
