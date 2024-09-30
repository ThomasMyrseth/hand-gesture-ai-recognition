import os
import subprocess


import os
import subprocess

def play_sound():
    subprocess.run(["afplay", "/System/Library/Sounds/Glass.aiff"])


def set_volume(level):
    """Set system volume to a percentage between 0-100."""
    if 0 <= level <= 100:
        os.system(f"osascript -e 'set volume output volume {level}'")
        play_sound()
    else:
        print("Volume level must be between 0 and 100")

def get_current_volume():
    """Get current system volume as a percentage."""
    output = subprocess.check_output("osascript -e 'output volume of (get volume settings)'", shell=True)
    return int(output.strip())

def increase_volume(amount):
    """Increase volume by a given percentage."""
    current_volume = get_current_volume()
    new_volume = min(current_volume + amount, 100)
    set_volume(new_volume)
    play_sound()

def decrease_volume(amount):
    """Decrease volume by a given percentage."""
    current_volume = get_current_volume()
    new_volume = max(current_volume - amount, 0)
    set_volume(new_volume)
    play_sound()


