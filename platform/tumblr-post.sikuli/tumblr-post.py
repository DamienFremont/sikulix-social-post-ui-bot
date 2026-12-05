import sys.argv

ARG_TEXT = "TEST #test"
ARG_IMAGE = "file:C:\Windows\Web\Wallpaper\Windows\img0.jpg"
SKIP_CONFIRMED = False

# parameters
if len(sys.argv) > 1:
    ARG_TEXT = sys.argv[1]
    ARG_IMAGE = sys.argv[2]
    SKIP_CONFIRMED = False

try:
    
    runScript("../platform/windows-fullscreen")    
    
# page loaded    
    wait("tumblr-post-image-1.png", 30)

    # post
    click("tumblr-post-image-2.png")
    sleep(1)
    
    # add text
    wait("tumblr-post-upload2.png", 10)
    type(Key.TAB)
    type(Key.TAB)
    type(Key.TAB)
    type(Key.TAB)
    type(Key.TAB)
    type(Key.TAB)
    sleep(1)
    runScript("../platform/windows-typelikehuman", ARG_TEXT)
    sleep(1)
    type(Key.ENTER)

    # upload picture   
    click("tumblr-post-upload2.png")
    click("tumblr-post-upload2.png")
    sleep(1)
    
    # select picture
    runScript("firefox-file-upload-2", ARG_IMAGE)
    sleep(3)
    
    # uploaded
    wait("1796478724364.png", 30)

    if ( SKIP_CONFIRMED is False):
        
        # submit
        click("1796478724364.png")
        
        #confirm without tags
        sleep(2)
        wait("tumblr-post-post-1.png", 3)
        click("tumblr-post-post-1.png")
        sleep(1)

finally:
    runScript("../platform/windows-fullscreen")    
    runScript("../platform/windows-takescreenshot", "-tumblr")
    keyUp()
