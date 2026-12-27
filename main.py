import argparse
from pathlib import Path

from PIL import Image, ImageOps, ImageFilter


def grayscale_filter(image):
    return image.convert('L')


def contrast_filter(image):
    return ImageOps.autocontrast(image, cutoff=5)


def blur_filter(image):
    return image.filter(ImageFilter.GaussianBlur(radius=2.4))


def median_filter(image, size):
    return image.filter(ImageFilter.MedianFilter(size=size))


def frame_filter(image):
    width, height = image.size
    return image.transform(
        (width + 100, height + 100),
        Image.EXTENT,
        (-10, -10, width + 10, height + 10),
        Image.BILINEAR
    )


def sepia_filter(image):
    sepia_image = Image.new('RGB', image.size)
    for x in range(image.width):
        for y in range(image.height):
            r, g, b = image.getpixel((x, y))
            new_r = int(r * 0.393 + g * 0.769 + b * 0.189)
            new_g = int(r * 0.349 + g * 0.686 + b * 0.168)
            new_b = int(r * 0.272 + g * 0.534 + b * 0.131)

            sepia_r = min(new_r, 255)
            sepia_g = min(new_g, 255)
            sepia_b = min(new_b, 255)

            sepia_image.putpixel((x, y), (sepia_r, sepia_g, sepia_b))
    return sepia_image


def main():
    parser = argparse.ArgumentParser(description="Программа для обработки фотографий")

    parser.add_argument(
        '--file_name',
        default='photo_1.jpg',
        help='Имя исходного изображения из папки image'
    )

    parser.add_argument('--grayscale', action='store_true', help='Ч/б фильтр')
    parser.add_argument('--contrast', action='store_true', help='Контрастный фильтр')
    parser.add_argument('--blur', action='store_true', help='Фильтр размытия')
    parser.add_argument('--median', action='store_true', help='Медианный фильтр')
    parser.add_argument('--frame', action='store_true', help='Фильтр рамки')
    parser.add_argument('--sepia', action='store_true', help='Фильтр сепия')

    args = parser.parse_args()

    Path("result").mkdir(exist_ok=True)

    original_image = Image.open(f"image/{args.file_name}")

    if args.grayscale:
        grayscale_filter(original_image).save("result/image_gray.jpg")
        print("Создан ч/б фильтр")

    if args.contrast:
        contrast_filter(original_image).save("result/image_contrast.jpg")
        print("Создан контрастный фильтр")

    if args.blur:
        blur_filter(original_image).save("result/image_blur.jpg")
        print("Создан фильтр размытия")

    if args.median:
        median_filter(original_image, 3).save("result/image_median_3.jpg")
        median_filter(original_image, 9).save("result/image_median_9.jpg")
        print("Создан медианный фильтр")

    if args.frame:
        frame_filter(original_image).save("result/image_frame.jpg")
        print("Создана рамка")

    if args.sepia:
        sepia_filter(original_image).save("result/image_sepia.jpg")
        print("Создан фильтр сепия")


if __name__ == "__main__":
    main()