import sys.argv

ARG_TEXT = "20230611_222051 #pet #cat #tabbycat #france @frimoussethecat (o.o)"
ARG_IMAGE = "file:C:\Windows\Web\Wallpaper\Windows\img0.jpg"
SKIP_CONFIRMED = True

# parameters
if len(sys.argv) > 1:
    ARG_TEXT = sys.argv[1]
    ARG_IMAGE = sys.argv[2]
    SKIP_CONFIRMED = False

try:

    # page loaded
    wait("insta-menu.png", 30)
    
    # post
    mouseMove("insta-menu-2.png")
    
    click("insta-post-create-btn.png")
    sleep(1)
    
    # upload picture
    click("insta-post-upload.png")
    sleep(1)
    
    # select picture
    runScript("firefox-file-upload-2", ARG_IMAGE)
    sleep(1)
    
    # next...
    wait("insta-post-next.png", 5)
    click("insta-post-next.png")
    sleep(2)
    click("insta-post-next.png")
    sleep(2)
    
    # type text
    click("instagram-post-text.png")
    runScript("../platform/windows-typelikehuman", ARG_TEXT)
    sleep(1)

    if ( SKIP_CONFIRMED is False):

        # submit
        click("insta-post-submit.png")
        
        # SUCCESS
        wait("insta-post-submit-check.png", 5)

finally:
    runScript("../platform/windows-takescreenshot", "-instagram")
    keyUp()
