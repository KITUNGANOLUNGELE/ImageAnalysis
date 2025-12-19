from PIL import Image, ImageDraw

def couper(w,h,cx,cy, image:Image.Image, imag_copy:Image.Image):
    im_w, im_h = image.size
    
    l = ((cx*2)-w)/2
    t = ((cy*2)-h)/2
    r = l + w
    b = t + h 
    
    draw = ImageDraw.Draw(imag_copy)
    
    draw.rectangle([(l,t),(r,b)], outline="red", width=20)
 
    
    return image.crop((l,t,r,b))


def imageRGB(img : Image.Image):
    img = img.convert("RGB")
    r,g,b = img.split()
    
    return (r,g,b)