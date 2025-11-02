cat > README.md << 'EOF'
# 🔐 GAN-Based Blockchain Steganography

Enterprise-grade steganographic system combining Generative Adversarial Networks with distributed blockchain verification.

## 🌟 Features

- **GAN-Inspired LSB Steganography**: Hide messages invisibly in images
- **Blockchain Verification**: SHA-256 hashing with immutable ledger
- **Full-Stack Application**: Python Flask backend + Web frontend
- **Cryptographic Security**: Industry-standard hash functions

## 🚀 Installation

### Prerequisites
- Python 3.11+
- pip

### Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/gan-blockchain-steganography.git
cd gan-blockchain-steganography
```

2. **Install dependencies**
```bash
cd backend
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

3. **Run the application**
```bash
python main.py
```

4. **Open frontend**
```
Open frontend/index.html in your browser
```

## 💻 Usage

### Encode Message
1. Upload cover image (PNG/JPG)
2. Enter secret message
3. Click "ENCODE MESSAGE"
4. Download stego image

### Decode Message
1. Upload stego image
2. Click "DECODE MESSAGE"
3. View extracted message + blockchain verification

### View Blockchain
1. Click "BLOCKCHAIN" tab
2. View all blocks and cryptographic hashes

## 🔧 Technical Details

### Algorithm
- **Method**: LSB (Least Significant Bit) embedding
- **Header**: 32-bit message length
- **Hash**: SHA-256 for verification
- **Blockchain**: Linked blocks with hash pointers

### API Endpoints
- `POST /api/encode` - Encode message
- `POST /api/decode` - Decode message
- `GET /api/blockchain` - Get blockchain
- `GET /api/download/<file>` - Download stego image

## 📊 Project Structure
```
gan-image-steganography/
├── backend/
│   ├── models/
│   │   ├── gan_model.py      # GAN steganography
│   │   └── blockchain.py     # Blockchain
│   ├── utils/
│   │   ├── encoder.py        # Encoder
│   │   └── decoder.py        # Decoder
│   ├── main.py               # Flask API
│   ├── config.py
│   └── requirements.txt
└── frontend/
    └── index.html            # Web UI
```

## 🔐 Security

### Strengths
- Visual imperceptibility
- SHA-256 cryptographic hash
- Blockchain immutability
- Noise injection for steganalysis resistance

### Limitations
- Vulnerable to advanced ML steganalysis
- No message encryption (add AES for production)
- Centralized blockchain

## 📚 Technologies

- **Python 3.11**: Backend
- **Flask**: REST API
- **NumPy/Pillow**: Image processing
- **SHA-256**: Cryptographic hashing
- **Vanilla JS**: Frontend

## 👤 Author

**Your Name**
- GitHub: [@yourusername](https://github.com/yourusername)

## 📄 License

MIT License

---

⭐ **Star this repo if you find it useful!**
EOF