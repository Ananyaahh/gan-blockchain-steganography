from models.gan_model import GANSteganography

class MessageDecoder:
    def __init__(self, blockchain):
        self.gan = GANSteganography()
        self.blockchain = blockchain
    
    def decode(self, image_bytes):
        message = self.gan.decode_message(image_bytes)
        image_hash = self.blockchain.calculate_image_hash(image_bytes)
        
        block = self.blockchain.verify_image_hash(image_hash)
        verified = block is not None
        
        return {
            'message': message,
            'image_hash': image_hash,
            'verified': verified,
            'block': block
        }