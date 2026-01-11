import os
import subprocess

INPUT_GIF = "test_comp.gif"
OUTPUT_GIF = "final_output.gif"

# Compression targets
TARGET_SIZE_MB = 5


def compress(lossy, colors=256, optimize=3, scale=None, skip_frames=False):
    """Compress GIF with given parameters"""
    scale_info = f", scale={scale}" if scale else ""
    skip_info = ", skip_2_frames" if skip_frames else ""
    print(f"  Trying: lossy={lossy}, colors={colors}, optimize={optimize}{scale_info}{skip_info}...", end=" ")
    
    cmd = [
        "gifsicle",
        "--lossy={}".format(lossy),
        "--optimize={}".format(optimize),
        "--colors={}".format(colors),
    ]
    
    if scale:
        cmd.append("--scale")
        cmd.append(str(scale))
    
    if skip_frames:
        cmd.append(f"{INPUT_GIF}#0-last/2")
    else:
        cmd.append(INPUT_GIF)
        
    cmd.extend(["-o", OUTPUT_GIF])

    try:
        subprocess.run(cmd, check=True, capture_output=True)
        size = os.path.getsize(OUTPUT_GIF) / (1024 * 1024)
        print(f"→ {size:.2f} MB")
        return size
    except subprocess.CalledProcessError as e:
        print(f"ERROR: {e.stderr.decode() if e.stderr else 'Unknown error'}")
        return float('inf')


def auto_compress():
    """Auto-search for optimal compression settings"""
    print("Starting intelligent compression search...\n")
    
    best_size = float('inf')
    best_config = None
    
    # Strategy 1: Balance lossy + high color palette
    print("Strategy 1: Fine-tuned lossy levels with 256 colors")
    for lossy in range(240, 301, 10):
        size = compress(lossy, colors=256, optimize=3)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 256}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=256")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    # Strategy 2: Slight color reduction (256 → 200)
    print("\nStrategy 2: Very high lossy + slight color reduction (200 colors)")
    for lossy in range(280, 321, 10):
        size = compress(lossy, colors=200, optimize=3)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 200}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=200")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    # Strategy 3: Scale down (90%)
    print("\nStrategy 3: Scale down to 90%")
    for lossy in [200, 250, 300]:
        size = compress(lossy, colors=256, optimize=3, scale=0.9)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 256, "scale": 0.9}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=256, scale=0.9")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return

    # Strategy 4: Scale down (80%)
    print("\nStrategy 4: Scale down to 80%")
    for lossy in [200, 250, 300]:
        size = compress(lossy, colors=256, optimize=3, scale=0.8)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 256, "scale": 0.8}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=256, scale=0.8")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return

    # Strategy 5: Scale down to 75%
    print("\nStrategy 5: Scale down to 75%")
    for lossy in [250, 300, 320]:
        size = compress(lossy, colors=256, optimize=3, scale=0.75)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 256, "scale": 0.75}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, scale=0.75")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return

    # Strategy 6: Aggressive combination (Scale 0.7 + Lossy 320)
    print("\nStrategy 6: Aggressive combination (Scale 0.7 + Lossy 320)")
    for lossy in [300, 320]:
        size = compress(lossy, colors=128, optimize=3, scale=0.7)
        if size < best_size:
            best_size = size
            best_config = {"lossy": lossy, "colors": 128, "scale": 0.7}
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=128, scale=0.7")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    print(f"\n⚠ Could not reach {TARGET_SIZE_MB}MB target.")
    print(f"Best attempt: {best_size:.2f} MB with {best_config}")
    print("\nOptions to improve further:")
    print("  1. Reduce frame count (remove duplicate/similar frames)")
    print("  2. Lower GIF resolution (scale down image dimensions)")
    print("  3. Reduce frame rate (increase frame duration)")
    print("  4. Use '--web' flag for web-optimized palette")
    print("  5. Consider WebP format instead (better compression)")


if __name__ == "__main__":
    auto_compress()
