import pyautogui
import time
import pyperclip  # to access clipboard content

# Wait a few seconds to switch to the target window
time.sleep(3)

# Define start (A) and end (B) coordinates
x1, y1 = 149, 407   # starting point
x2, y2 = 1003, 863   # ending point

# Move and click at the start position
pyautogui.click(x1, y1)

pyautogui.moveTo(x1, y1, duration=0.3)
pyautogui.mouseDown()  # hold click
pyautogui.moveTo(x2, y2, duration=0.5)  # drag to end position
pyautogui.mouseUp()    # release click (text selected)

# Copy selected text (Ctrl+C on Windows/Linux or Command+C on Mac)
pyautogui.hotkey('command', 'c')
time.sleep(0.2)  # give time for clipboard update

# Read from clipboard
copied_text = pyperclip.paste()

print("Copied text:")
print(copied_text)
