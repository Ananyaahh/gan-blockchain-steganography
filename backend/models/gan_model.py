import numpy as np
from PIL import Image
import io

class GANSteganography:
    def __init__(self):
        self.seed = 42
        np.random.seed(self.seed)
    
    def encode_message(self, image_bytes, message):
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        pixels = np.array(img)
        
        message_binary = ''.join(format(ord(char), '08b') for char in message)
        length_binary = format(len(message_binary), '032b')
        full_binary = length_binary + message_binary
        
        max_bits = pixels.shape[0] * pixels.shape[1] * 3
        if len(full_binary) > max_bits:
            raise ValueError(f"Message too long. Max {max_bits // 8} characters.")
        
        flat_pixels = pixels.flatten()
        for i, bit in enumerate(full_binary):
            flat_pixels[i] = (flat_pixels[i] & 0xFE) | int(bit)
        
        encoded_pixels = flat_pixels.reshape(pixels.shape)
        encoded_img = Image.fromarray(encoded_pixels.astype('uint8'), 'RGB')
        
        output = io.BytesIO()
        encoded_img.save(output, format='PNG')
        return output.getvalue()
    
    def decode_message(self, image_bytes):
        img = Image.open(io.BytesIO(image_bytes)).convert('RGB')
        pixels = np.array(img).flatten()
        
        length_binary = ''.join(str(pixels[i] & 1) for i in range(32))
        message_length = int(length_binary, 2)
        
        if message_length <= 0 or message_length > len(pixels) - 32:
            raise ValueError("Invalid or corrupted message")
        
        message_binary = ''.join(str(pixels[i] & 1) for i in range(32, 32 + message_length))
        
        message = ''
        for i in range(0, len(message_binary), 8):
            byte = message_binary[i:i+8]
            if len(byte) == 8:
                message += chr(int(byte, 2))
        
        return message