import pyautogui as pa
import time
pa.PAUSE = 1

pa.press('win')
pa.write("brave")
pa.press('ENTER')
pa.write("youtube.com")
pa.press('ENTER')
time.sleep(4)
pa.click(x=495, y=143)
pa.write("ei nerd")
pa.press('ENTER')
time.sleep(4)
pa.click(x=513, y=589)
pa.press('ENTER')
