import numpy as np
from pytesseract import Output
import cv2
import pytesseract
from PIL import ImageFont,Image,ImageDraw

def main():
    input_path = "img/testar2.png"
    config_tesseract = "--tessdata-dir tessdata"
  
    img = cv2.imread(input_path)
    if img is None:
        print(f"Arquivo '{input_path}' não encontrado.")
        return
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    data = pytesseract.image_to_data(rgb,config=config_tesseract, lang='por', output_type=Output.DICT)
    img = draw_boxes(rgb,data)
    out_path = "select-text_boxes.png"
    out_bgr = cv2.cvtColor(img, cv2.COLOR_RGB2BGR)
    cv2.imwrite(out_path, out_bgr)    
    

def write_text(text, x,y, img,font,tamanho_font=20):
    font = ImageFont.truetype(font, tamanho_font)
    img_pil = Image.fromarray(img)
    draw=ImageDraw.Draw(img_pil)
    draw.text((x,y-tamanho_font), text, font=font)
    img = np.array(img_pil)
    return img

def draw_boxes(img, data, color=[255,100,0]):
    min_conf=0
    for i in range(0, len(data['text'])):
        if int(data['conf'][i]) > min_conf:
            (x, y, w, h) = (data['left'][i], data['top'][i], data['width'][i], data['height'][i])
            img = cv2.rectangle(img, (x, y), (x + w, y + h), color, 2)
            texto=data['text'][i]
            img= write_text(texto, x, y, img,font="fonts/calibri.ttf")
    return img

if __name__ == "__main__":
    main()