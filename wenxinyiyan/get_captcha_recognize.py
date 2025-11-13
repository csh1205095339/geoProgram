import requests
from PIL import Image
from io import BytesIO
from ddddocr import DdddOcr
def get_captcha_recognize(image_url):
	# response = requests.get(image_url)
	# with open("captcha.jpg", "wb") as code:
	# 	code.write(response.content)
	# image = Image.open(BytesIO(response.content))
	image = Image.open("captcha.jpg")
	ocr = DdddOcr(show_ad=False)
	ocr.set_ranges(charset_range=2)
	result = ocr.classification(image, probability=True)
	s = ""
	for i in result['probability']:
		s += result['charsets'][i.index(max(i))]
	print(s)
	# print(result)

if __name__ == '__main__':
	get_captcha_recognize("https://passport.baidu.com/cgi-bin/genimage?tcPcb1fed7977771ad4021718765a01097d80e5173bb801a8c8")