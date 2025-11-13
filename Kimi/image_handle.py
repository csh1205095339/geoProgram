from PIL import Image

# 打开图片
img = Image.open("kimi_verify_code.jpg")

# 定义剪切区域 (left, upper, right, lower)
crop_box = (0, 0, 480, 240)

# 进行剪切
cropped_img = img.crop(crop_box)

# 保存结果
cropped_img.save("kimi_verify_code_result.jpg")

# 显示剪切后的图片
cropped_img.show()