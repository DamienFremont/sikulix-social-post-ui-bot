import sys.argv

ARG_TEXT = "20220730_220243 #pet #cat #tabbycat #france @frimoussethecat (o.o)"
ARG_IMAGE = "file:C:\Windows\Web\Wallpaper\Windows\img0.jpg"

# parameters
if len(sys.argv) > 1:
    ARG_TEXT = sys.argv[1]
    ARG_IMAGE = sys.argv[2]
    
try:

    # page loaded
    wait("threads-post-create-2.png", 30)
    
    # post
    click("threads-post-create-2.png")
        
    # upload picture
    click("1796035592511.png")
    sleep(1)
    
    # select picture
    runScript("firefox-file-upload-2", ARG_IMAGE)
    sleep(3)

    # add text
    type(Key.TAB, KEY_SHIFT)
    sleep(1)
    runScript("../platform/windows-typelikehuman", ARG_TEXT)
    sleep(1)
    
    # submit
    click("1796641293119.png")   

finally:
    runScript("../platform/windows-takescreenshot", "-threads")
    keyUp()
