# CPS121 Project 3
# Written: <11/14/25> <Johnson Hincken> <johnson.hincken@gordon.edu>
# 
# <This program creates a collage made up of multiple different image transformations
#  such as rotations (left and right), mirroring, edge detection, grayscale, night vision, blending, 
#  and utilizing shrinking and enlarging images.>
#
# Change each occurrence of "_" in the list below to be "Y" or "N" to indicate
# whether or not the given transformation is implemented in your program.
#
#   Can be done using just getPixels()
#   Y Altering colors of the image
#   Y Grayscale
#   Y Making darker or lighter
#   N Sepia-toned
#   N Posterized
#   Need nested loops
#   Y Mirrorizing
#   Y Edge detection
#   N Chromakey (change background)
#   N Blurring
#   Need nested loops and alter size or shape
#   Y Rotation
#   Y Cropping 
#   N Shifting
#   Other transformations
#   Y Blending (pic1 and pic2)
#   Y Shrinking
#   Y Enlarging
# ============================================================================

import GCPictureTools as pgt
import pygame as pg
import os, sys
import traceback

# ============================================================================
# ================ Start making changes after this comment ===================
# ============================================================================

# ---- SUPPORTING FUNCTIONS SHOULD GO HERE ----

def createCollage():
    """Create a collage.
 
    Returns
    -------
    Picture
        the collage.
    """
    # create "canvas" on which to make a collage.  You may exchange the
    # width and height values if you prefer a landscape orientation.
    collage = pgt.Picture(700, 950)


    # ---- YOUR CODE TO BUILD THE COLLAGE GOES HERE ----
    # Notice that this is **inside** the createCollage() function.  Because
    # createCollage() should be a "one-and-only-one-thing" function, you
    # should use supporting functions to do transformations, etc.  These
    # supporting functions should be defined below, after the code for this
    # function.

    org_pic1 = pgt.Picture('pac_man.jpg')
    org_pic2 = pgt.Picture('elmo.jpg')
    org_pic3 = pgt.Picture('scot.jpg')
    org_pic4 = pgt.Picture('knight.jpg')


    #transformation #1: blend 2 images into 1
    pic1 = shrink(org_pic1,0.5)
    pic2 = shrink(org_pic2,0.4)
    crop_pic1 = cropIT(pic1,300,300)
    crop_pic2 = cropIT(pic2,300,300)
    blend_pic = blend(crop_pic1,crop_pic2,0.6)

    #adding original pac-man to collage
    pic1.copyInto(collage,-20,-20)

    #transformation #2: pac-man is rotated right once and using edge detection
    crop_pic1 = cropIT(pic1,200,200)
    pic_rotateR = rotate90R(pic1)
    pic_edge = edge(pic_rotateR)

    #adding edge detection pac-man to collage
    pic_edge.copyInto(collage, 210, -20)

    #adding blended pac-man with elmo to collage
    blend_pic.copyInto(collage, 450, 0)

    #adding original elmo to collage
    pic2 = shrink(org_pic2,0.3)
    pic2.copyInto(collage,-20,220)

    #adding original lion to collage
    pic3 = shrink(org_pic3,0.7)
    pic3.copyInto(collage, 0, 800)

    #transformation #3: lion is rotated left 2 times and make blue darker
    rotateL = rotate90L(pic3)
    pic_rotateL = rotate90L(rotateL)
    pic_blue = blueIT(pic_rotateL)

    #transformation #4: sunset lion 
    pic3 = shrink(org_pic3,0.6)
    sunset = makeSunsetPixel(pic3)

    #adding sunset lion to collage
    sunset.copyInto(collage, 500, 810)

    #adding upside down blue lion to collage
    pic_blue1 = shrink(pic_blue,0.95)
    pic_blue1.copyInto(collage, 270, 785)

    #transformation #5: image is split vertically, adds nightvision
    pic2 = shrink(org_pic2,0.25)
    pic_night = night_vision(pic2)
    pic_splitV = mirrorVertical(pic_night)

    #adding split elmo with nightvision to collage
    mag_splitV = shrink(pic_splitV,1.2)
    mag_splitV.copyInto(collage, 220, 230)

    #transformation #6: image is made like night and mirrored horizontally
    pic4 = shrink(org_pic4,0.5)
    pic_night = makeNight(pic4)
    pic_splitH = mirrorHorizontal(pic_night)

    #adding knight with make night and split horizontally to collage
    pic_splitH1 = shrink(pic_splitH,1.9)
    pic_splitH1.copyInto(collage, 230, 590)

    #adding normal knight to collage
    pic4 = shrink(org_pic4,1)
    pic4.copyInto(collage,-20,600)

    #transformation #7: grayscale
    pic_gray = grayScale(pic4)

    #adding gray knight to collage
    pic_gray.copyInto(collage,449,600)

    #transformation #8: elmo is upside down
    pic2 = shrink(org_pic2,0.3)
    pic_right = rotate90R(pic2)
    pic_upside_down = rotate90R(pic_right)

    #adding upside down elmo to collage
    pic_upside_down.copyInto(collage,450,230)

    return collage

def edge(canvas):
    '''
    Purpose: edge detection on picture
    Arguments: canvas is the picture selected to be processed
    Returns: edge detected picture
    Raises: None
    '''
    height = canvas.getHeight()
    width = canvas.getWidth()
    for p in canvas.getPixels():
        red = p.getRed()
        green = p.getGreen()
        blue = p.getBlue()
        x = p.getX()
        y = p.getY()
        p1= pgt.Pixel(p.getPicture(), p.getX()+1, p.getY()+1)
        if y < height-1 and x < width-1:
            sum = red+green+blue
            sum2 = p1.getRed()+p1.getGreen() + p1.getBlue()
            diff = min(255, abs(sum2-sum))
            canvas.setColor(p.getX(),p.getY(), (diff, diff, diff))
    return canvas

def rotate90R(pic):
   """
   Purpose: rotates picture to the right by 90 degrees
   Arguments: pic is the selected image to be rotated.
   Returns: rotated picture
   Raises: None
   """
   width = pic.getWidth()
   height = pic.getHeight()

   canvas = pgt.Picture(height,width)
   for col in range(0, width):
      for row in range(0, height):
         color = pic.getColor(col, row)
         canvas.setColor(height-1-row,col, color)
   return canvas 

def rotate90L(pic):
   """
   Purpose: rotate picture 90 degrees to the left
   Arguments: pic is the picture selected to be processed
   Returns: rotated picture
   Raises: None
   """
   width = pic.getWidth()
   height = pic.getHeight()

   canvas = pgt.Picture(height,width)
   for col in range(0, width):
      for row in range(0, height):
         color = pic.getColor(col, row)
         canvas.setColor(row,width-1-col, color)
   return canvas 

def blueIT(picture):
   """
   Purpose: makes blue pixels in picture totally saturated in blue
   Arguments: picture is the picture selected to be processed
   Returns: picture now with stronger blue tones
   Raises: None
   """
   height= picture.getHeight()
   width = picture.getWidth()

   for x in range(width):
        for y in range(height):
            pixel = picture.getPixel(x,y) 
            if pixel.getBlue() > pixel.getRed() and pixel.getBlue() > pixel.getGreen():
               pixel.setBlue(255)
   return picture

def night_vision(picture):
   """
   Purpose: makes picture look like infrared night vision
   Arguments: picture is the picture selected to be processed
   Returns: picture with night-vision effect 
   Raises: None
   """
   for x in range(0, picture.getWidth()):
      for y in range(0, picture.getHeight()):
         p = picture.getPixel(x, y)
         newRed = p.getRed() * 0.299
         newGreen = p.getGreen() * 0.587
         newBlue = p.getBlue() * 0.114

         color = 255 - (newRed + newGreen + newBlue)
         
         p.setRed(color)
         p.setGreen(color)
         p.setBlue(color)
   return picture

def mirrorVertical(source):
    """
    Purpose: mirrors the picture vertically down the middle
    Arguments: source is the picture selected to be processed
    Returns: vertically mirrored picture 
    Raises: None
    """
    mirrorPoint = int(source.getWidth() / 2)
    width = source.getWidth()
    for y in range(0, source.getHeight()):
        for x in range(0,mirrorPoint):
            leftPixel = source.getPixel(x,y)
            rightPixel = source.getPixel(width-x-1,y)
            color = leftPixel.getColor()
            rightPixel.setColor(color)
    return source

def mirrorHorizontal(source):
    """
    Purpose: mirrors the picture horizontally across the middle
    Arguments: source is the picture selected to be processed
    Returns: horizontally mirrored picture 
    Raises: None
    """
    mirrorPoint = int(source.getHeight() / 2)
    height = source.getHeight()
    for x in range(0, source.getWidth()):
        for y in range(0, mirrorPoint):
            topPixel = source.getPixel(x,y)
            bottomPixel = source.getPixel(x, height-y-1)
            color = topPixel.getColor()
            bottomPixel.setColor(color)
    return source

def blend(pic1, pic2, alpha):
    """
    Purpose: blends two pictures together with a specified transparency (alpha)
    Arguments: pic1 is the first picture selected to be processed, pic2 is 
               the second picture to be processed, and alpha is the blending factor
    Returns: the blended picture 
    Raises: none
    """
    width = min(pic1.getWidth(), pic2.getWidth())
    height = min(pic1.getHeight(), pic2.getHeight())

    newPic = pgt.Picture(width,height)

    for x in range(width):
        for y in range(height):
            p1 = pic1.getPixel(x,y)
            p2 = pic2.getPixel(x,y)

            p1_red = p1.getRed()
            p2_red = p2.getRed()
            p1_green = p1.getGreen()
            p2_green = p2.getGreen()
            p1_blue = p1.getBlue()
            p2_blue = p2.getBlue()

            r = int(p1_red * alpha) + (p2_red *(1-alpha))
            g = int(p1_green * alpha) + (p2_green *(1-alpha))
            b = int(p1_blue * alpha) + (p2_blue *(1-alpha))

            r = max(0, min(255, r))
            g = max(0, min(255, g))
            b = max(0, min(255, b))

            newPic.setColor(x,y,(r,g,b))
    return newPic

def grayScale(picture):
   """
   Purpose: makes the picture gray by averaging the RGB values
   Arguments: picture is the picture selected to be processed
   Returns: the gray picture 
   Raises: None
   """
   for x in range(0, picture.getWidth()):
      for y in range(0, picture.getHeight()):
         p = picture.getPixel(x, y)
         value = int((p.getRed() + p.getGreen() + p.getBlue()) / 3)
         p.setRed(value)
         p.setGreen(value)
         p.setBlue(value)
   return picture

def makeNight(picture):
   """
   Purpose: darkens the picture to make it appear like nighttime
   Arguments: picture is the picture selected to be processed
   Returns: the darkened, nighttime picture 
   Raises: None
   """
   for x in range(0, picture.getWidth()):
      for y in range(0, picture.getHeight()):
         p = picture.getPixel(x, y)
         p.setRed(p.getRed()*0.5)
         p.setGreen(p.getGreen()*0.5)
   return picture

def makeSunsetPixel(picture):
 """
 Purpose: makes the picture appear warmer in tone and like under a sunset
 Arguments: picture is the picture selected to be processed
 Returns: the warmer toned picture 
 Raises: None
 """
 for p in picture.getPixels():
    p.setBlue(p.getBlue()*0.5)
    p.setGreen(p.getGreen()*0.5)
 return picture

def cropIT(picture,newWidth, newHeight):
   """
   Purpose: crops the picture starting from the center dimensions
   Arguments: picture is the picture selected to be processed, newWidth
              is the desired new width, newHeight is the desired new height
   Returns: the cropped picture centered from the original
   Raises: None
   """
   original_height = picture.getHeight()
   original_width = picture.getWidth()

   newWidth = min(newWidth, original_width)
   newHeight = min(newHeight, original_height)

   row_start = (original_height - newHeight) // 2
   row_end = row_start + newHeight

   col_start = (original_width - newWidth) // 2
   col_end = col_start + newWidth

   cropPic = pgt.Picture(newWidth,newHeight)
   for x in range(newWidth):
        for y in range(newHeight):
            color = picture.getColor(col_start + x, row_start + y)
            cropPic.setColor(x, y, color)
   return cropPic

def shrink(picture, mag):
    """
    This shrink function was modified from the magnify function in 
    GCPictureTools so that the images can be shrunken down (or magnified 
    using values above 1) to fit on the collage.
    
    Purpose: to shrink (or enlarge) by a magnification factor 
    Arguments: picture is the picture selected to be processed, 
               mag is the scaling factor
    Returns: the shrunken (or enlarged) image
    Raises: None
    """
    magnification = mag

    height = picture.getHeight()
    width = picture.getWidth()

    new_width = int(width * magnification)
    new_height = int(height * magnification)

    shrink_pic = pgt.Picture(new_width, new_height)

    for x in range(new_width):
        for y in range(new_height):
            org_x = int(x / magnification)
            org_y = int(y / magnification)
        
            color = picture.getColor(org_x, org_y)
            shrink_pic.setColor(x,y,color)
    return shrink_pic




def createDocType():
    """
    Purpose: returns HTML5 doctype
    Arguments: none
    Returns: string for HTML5 doctype
    Raises: None
    """
    return '<!DOCTYPE html>\n'

def startHTML():
    """
    Purpose: returns the start of html tag
    Arguments: none
    Returns: string for within <html>
    Raises: None
    """
    return '<html>\n\n'

def endHTML():
    """
    Purpose: returns the end of html tag
    Arguments: none
    Returns: string for within <html>
    Raises: None
    """
    return '</html>\n'

def createHead(title):
    """
    Purpose: returns a <head> section containing the <title>
    Arguments: title is what shows up as the string in the tab on chrome
    Returns: string for the <head> section with the title
    Raises: None
    """
    return f"<head><title>{title}</title></head>"

def startBody():
    """
    Purpose: returns the start of <body> tag
    Arguments: none
    Returns: string for within <body>
    Raises: None
    """
    return '<body>\n'

def endBody():
    """
    Purpose: returns the end of <body> tag
    Arguments: none
    Returns: string for within <body>
    Raises: None
    """
    return '</body>\n'

def createImage(src, alt):
    """
    Purpose: returns the <img> tag 
    Arguments: src is the filename of the image
               alt is the alternative text for the image
    Returns: string with <img> 
    Raises: None
    """
    return f'<img src="{src}" alt="{alt}" />\n'

def createWebPage(imageFile, webPageFile):
    """Create web page that contains the collage.
    Parameter: imageFile - the image file name 
    Parameter: webPageFile - the finename of the output web page 
    Returns
    -------
    nothing
    """
    htmlFile = open(webPageFile, "wt")

    htmlFile.write(createDocType())
    htmlFile.write(startHTML())
    htmlFile.write(createHead("My Collage"))
    htmlFile.write(startBody())
    htmlFile.write(createImage(imageFile, "Collage Image"))
    htmlFile.write(endBody())
    htmlFile.write(endHTML())
    
    print("output file:", htmlFile.name)
    htmlFile.close()    







# ============================================================================
# ============== Do NOT make any changes below this comment ==================
# ============================================================================

if __name__ == '__main__':

    # first command line argument, if any, is name of image file for output
    # second command line argument, if any, is name of the output html file name
    collageFile = None
    htmlFileName = "webpage.html"  #Default name

    if len(sys.argv) > 1:
        collageFile = sys.argv[1]
    if len(sys.argv) > 2:
        htmlFile = sys.argv[2]    

    # temporarily set media path to project directory
    scriptDir = os.path.dirname(os.path.realpath(sys.argv[0]))

    # create the collage
    
    collage = createCollage()
    #collage.display()

    try:
        # either show collage on screen or write it to file
        if collageFile is None:
            collage.display()
            input('Press Enter to quit...')
        else:
            print(f'Saving collage to {collageFile}')
            collage.save(collageFile)
            createWebPage(collageFile, htmlFileName)
    except:
        print('Could not show or save picture')

