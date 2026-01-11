import os
import subprocess

INPUT_GIF = "test_comp.gif"
OUTPUT_GIF = "final_output.gif"

# Compression targets
TARGET_SIZE_MB = 5


def compress(lossy, colors=256, optimize=3):
    """Compress GIF with given parameters"""
    print(f"  Trying: lossy={lossy}, colors={colors}, optimize={optimize}...", end=" ")
    cmd = [
        "gifsicle",
        "--lossy={}".format(lossy),
        "--optimize={}".format(optimize),
        "--colors={}".format(colors),
        INPUT_GIF,
        "-o",
        OUTPUT_GIF,
    ]
    try:
        subprocess.run(cmd, check=True, capture_output=True)
        size = os.path.getsize(OUTPUT_GIF) / (1024 * 1024)
        print(f"→ {size:.2f} MB")
        return size
    except subprocess.CalledProcessError as e:
        print(f"ERROR")
        return float('inf')


def auto_compress():
    """Auto-search for optimal compression settings"""
    print("Starting intelligent compression search...\n")
    
    best_size = float('inf')
    best_config = None
    
    # Strategy 1: Balance lossy + high color palette
    print("Strategy 1: Fine-tuned lossy levels with 256 colors")
    for lossy in range(240, 301, 5):
        size = compress(lossy, colors=256, optimize=3)
        if size < best_size:
            best_size = size
            best_config = (lossy, 256)
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=256")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    # Strategy 2: Slight color reduction (256 → 200)
    print("\nStrategy 2: Very high lossy + slight color reduction (200 colors)")
    for lossy in range(290, 321, 5):
        size = compress(lossy, colors=200, optimize=3)
        if size < best_size:
            best_size = size
            best_config = (lossy, 200)
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=200")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    # Strategy 3: Moderate color reduction (256 → 180)
    print("\nStrategy 3: Extreme lossy + moderate color reduction (180 colors)")
    for lossy in range(300, 321, 5):
        size = compress(lossy, colors=180, optimize=3)
        if size < best_size:
            best_size = size
            best_config = (lossy, 180)
        if size <= TARGET_SIZE_MB:
            print(f"\n✓ SUCCESS! Reached target with lossy={lossy}, colors=180")
            print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
            return
    
    # Strategy 4: Last resort - reasonable color reduction (256 → 160)
    print("\nStrategy 4: Maximum lossy + reasonable color reduction (160 colors)")
    size = compress(320, colors=160, optimize=3)
    if size < best_size:
        best_size = size
        best_config = (320, 160)
    if size <= TARGET_SIZE_MB:
        print(f"\n✓ SUCCESS! Reached target with lossy=320, colors=160")
        print(f"Output: {OUTPUT_GIF} ({size:.2f} MB)")
        return
    
    print(f"\n⚠ Could not reach {TARGET_SIZE_MB}MB target.")
    print(f"Best attempt: {best_size:.2f} MB with lossy={best_config[0]}, colors={best_config[1]}")
    print("\nOptions to improve further:")
    print("  1. Reduce frame count (remove duplicate/similar frames)")
    print("  2. Lower GIF resolution (scale down image dimensions)")
    print("  3. Reduce frame rate (increase frame duration)")
    print("  4. Use '--web' flag for web-optimized palette")
    print("  5. Consider WebP format instead (better compression)")


if __name__ == "__main__":
    auto_compress()
