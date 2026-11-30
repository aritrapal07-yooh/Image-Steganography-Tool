
from PIL import Image

def encode_image(input_path, message, output_path):
    try:
        # Open and convert image to RGB
        image = Image.open(input_path).convert("RGB")
        pixels = list(image.getdata())

        # Convert message into binary
        message_bytes = message.encode("utf-8")
        length_header = len(message_bytes).to_bytes(4, "big")

        data = length_header + message_bytes
        binary_message = ''.join(format(byte, '08b') for byte in data)

        # Check image capacity
        if len(binary_message) > len(pixels) * 3:
            return False, "Message is too large for this image."

        new_pixels = []
        bit_index = 0

        for pixel in pixels:
            new_pixel = []

            for channel in pixel:
                if bit_index < len(binary_message):
                    bit = int(binary_message[bit_index])
                    channel = (channel & 254) | bit
                    bit_index += 1

                new_pixel.append(channel)

            new_pixels.append(tuple(new_pixel))

        # Save encoded image as PNG
        encoded_image = Image.new("RGB", image.size)
        encoded_image.putdata(new_pixels)
        encoded_image.save(output_path, format="PNG")

        return True, "Message hidden successfully!"

    except Exception as error:
        return False, str(error)
