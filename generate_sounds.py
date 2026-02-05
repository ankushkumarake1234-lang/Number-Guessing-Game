"""
🎵 SIMPLE SOUND GENERATOR
=========================

Ye script basic beep sounds generate kar sakta hai for the game.
Agar aapke paas actual sound files nahi hain, tab ye use kar sakte ho.

Requirements: 
- numpy (pip install numpy)
- scipy (pip install scipy)

Usage:
python generate_sounds.py
"""

import numpy as np
from scipy.io import wavfile
import os

def generate_beep(filename, frequency=440, duration=0.2, sample_rate=44100):
    """
    Simple beep sound generate karo
    
    Parameters:
    - filename: Save karne ka naam
    - frequency: Sound ka pitch (Hz mein)
    - duration: Kitne second ki sound (seconds)
    - sample_rate: Quality (44100 standard hai)
    """
    # Time array banao
    t = np.linspace(0, duration, int(sample_rate * duration))
    
    # Sine wave generate karo
    wave = np.sin(2 * np.pi * frequency * t)
    
    # Volume control (0 to 1)
    wave = wave * 0.3
    
    # Add fade in/out to avoid clicks
    fade_samples = int(sample_rate * 0.01)  # 10ms fade
    wave[:fade_samples] *= np.linspace(0, 1, fade_samples)
    wave[-fade_samples:] *= np.linspace(1, 0, fade_samples)
    
    # Convert to 16-bit integer
    wave = (wave * 32767).astype(np.int16)
    
    # Save as WAV file
    wavfile.write(filename, sample_rate, wave)
    print(f"✅ Created: {filename}")

def main():
    """Main function - saare sounds generate karo"""
    
    # Sounds folder banao agar nahi hai
    if not os.path.exists('sounds'):
        os.makedirs('sounds')
    
    print("🎵 Generating sound effects...")
    print("=" * 50)
    
    # Different sounds with different frequencies
    sounds = {
        'sounds/click.wav': (800, 0.1),      # High pitch, short - click
        'sounds/wrong.wav': (200, 0.3),      # Low pitch - wrong
        'sounds/correct.wav': (600, 0.4),    # Medium pitch - correct
        'sounds/win.wav': (700, 0.6),        # Victory sound
        'sounds/lose.wav': (150, 0.5),       # Sad sound
    }
    
    for filename, (freq, dur) in sounds.items():
        generate_beep(filename, frequency=freq, duration=dur)
    
    print("=" * 50)
    print("✨ All sounds generated successfully!")
    print("💡 Tip: For better sounds, download from freesound.org")
    print("🎮 Now run the game and uncomment sound loading code!")

if __name__ == "__main__":
    try:
        main()
    except ImportError as e:
        print("❌ Error: Required libraries missing!")
        print("\n📦 Install them using:")
        print("   pip install numpy scipy")
        print("\nOr download sounds manually from:")
        print("   https://freesound.org/")
        print("   https://mixkit.co/free-sound-effects/")
