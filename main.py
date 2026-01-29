from PIL import Image

def luminance_to_ascii(luminance, gradient, step):
    index = min(len(gradient) - 1, luminance // step)
    return gradient[index]

def rgb_luminance(r, g, b):
    return int((r + g + b) / 3)

def image_to_ascii(image_path, ascii_gradient):
    img = Image.open(image_path).convert("RGBA")
    width, height = img.size
    pixels = img.load()

    step = 256 // len(ascii_gradient)

    for y in range(height):
        for x in range(width):
            r, g, b, a = pixels[x, y]
            lum = rgb_luminance(r, g, b)
            print(luminance_to_ascii(lum, ascii_gradient, step), end=' ')
        print()

def main():
    ascii_gradient = ".:-=+*#%@"
    image_to_ascii("pixel_art.png", ascii_gradient)

if __name__ == "__main__":
    main()
