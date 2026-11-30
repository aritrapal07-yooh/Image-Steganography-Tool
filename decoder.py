
from PIL import Image


def decode_image(image_path):
    try:
        image = Image.open(image_path).convert("RGB")
        pixels = list(image.getdata())

        # Read the first 32 bits (message length)
        bits = []

        for pixel in pixels:
            for channel in pixel:
                bits.append(str(channel & 1))

                if len(bits) == 32:
                    break

            if len(bits) == 32:
                break

        length_bytes = bytes(
            int(''.join(bits[i:i+8]), 2)
            for i in range(0, 32, 8)
        )

        message_length = int.from_bytes(length_bytes, "big")

        # Extract message bits
        required_bits = message_length * 8
        message_bits = []
        count = 0

        for pixel in pixels:
            for channel in pixel:
                if count >= 32 and len(message_bits) < required_bits:
                    message_bits.append(str(channel & 1))

                count += 1

                if len(message_bits) == required_bits:
                    break

            if len(message_bits) == required_bits:
                break

        if len(message_bits) != required_bits:
            return False, "Incomplete or invalid hidden message."

        message_bytes = bytes(
            int(''.join(message_bits[i:i+8]), 2)
            for i in range(0, required_bits, 8)
        )

        message = message_bytes.decode("utf-8")

        return True, message

    except Exception as error:
        return False, str(error)
