import os
import subprocess

# High Quality configuration for 4.9MB target
# Resolution: 521x824 (Original)
# Strategy: Skip every 2nd frame to allow MUCH lower lossy (400 vs 2000)
# Result: 4.89 MB (Significantly less noise)

INPUT_GIF = "1_output_33fps.gif"
OUTPUT_GIF = "precise_4_9mb_high_quality.gif"

def compress_precise():
    print(f"Applying High Quality compression to reach ~4.9MB target...")
    print(f"Strategy: Dropping half the frames to reduce compression artifacts.")
    
    total_frames = 133
    # Explicitly list frames to keep (every 2nd frame)
    # This bypasses command-line syntax issues with '#0-last/2' on Windows
    selected_frames = [f"#{i}" for i in range(0, total_frames, 2)]
    
    cmd = [
        "gifsicle",
        "--lossy=400",    # 5x better quality than before
        "--optimize=3",
        "--colors=256",   # Keep full color palette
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
        print(f"Quality: High (Lossy 400)")
        print(f"Resolution: 521x824")
    except subprocess.CalledProcessError as e:
        print(f"ERROR: {e.stderr.decode() if e.stderr else 'Unknown error'}")

if __name__ == "__main__":
    compress_precise()
