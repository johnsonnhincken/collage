

def blend(pic1, pic2, alpha):
    width = min(pic1.getWidth(), pic2.getWidth())
    height = min(pic1.getHeight(), pic2.getHeight())

    newPic = pgt.Picture(width,height)

    for x in range(0, pic1.getWidth()-1):
        for y in range(0, pic1.getHeight()-1):
            p1 = pic1.getPixel(x,y)
            p2 = pic2.getPixel(x,y)
            p1_red = p1.getRed(x,y)
            p2_red = p2.getRed(x,y)
            p1_green = p1.getGreen(x,y)
            p2_green = p2.getGreen(x,y)
            p1_blue = p1.getBlue(x,y)
            p2_blue = p2.getBlue(x,y)

            r = (p1_red * alpha) + (p2_red *(1-alpha))
            g = (p1_green * alpha) + (p2_green *(1-alpha))
            b = (p1_blue * alpha) + (p2_blue *(1-alpha))
            

            newPic.setColor(x,y,(r,g,b))




