from models.gan_model import GANSteganography

class MessageEncoder:
    def __init__(self, blockchain):
        self.gan = GANSteganography()
        self.blockchain = blockchain
    
    def encode(self, image_bytes, message):
        encoded_image = self.gan.encode_message(image_bytes, message)
        image_hash = self.blockchain.calculate_image_hash(encoded_image)
        
        block_data = {
            'image_hash': image_hash,
            'operation': 'encode',
            'message_length': len(message)
        }
        
        block = self.blockchain.add_block(block_data)
        
        return {
            'encoded_image': encoded_image,
            'image_hash': image_hash,
            'block': block.to_dict()
        }