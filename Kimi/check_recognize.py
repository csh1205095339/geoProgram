from PIL import Image, ImageDraw


def draw_circle_on_image(image_path, center, radius=2, output_path="output_image.png"):
    # 打开图片
    img = Image.open(image_path)

    # 创建一个可以在图像上绘制的对象
    draw = ImageDraw.Draw(img)

    # 计算圆圈的边界框（bounding box）
    left = center[0] - radius
    top = center[1] - radius
    right = center[0] + radius
    bottom = center[1] + radius

    # 在图像上绘制一个圆圈
    draw.ellipse([left, top, right, bottom], outline="red", width=2)  # 设置圆圈的颜色为红色，边框宽度为2

    # 保存结果图像
    img.save(output_path)
    img.show()  # 显示图像


# 示例：在 (50, 50) 这个像素点上画一个半径为2的圆圈
image_path = "kimi_verify_code.jpg"  # 输入图像的路径
center = (105, 115)  # 圆心坐标
center1 = (186, 46)
center2 = (264, 135)
draw_circle_on_image(image_path, center)
draw_circle_on_image(image_path, center1)
draw_circle_on_image(image_path, center2)

print(160/(320/480))