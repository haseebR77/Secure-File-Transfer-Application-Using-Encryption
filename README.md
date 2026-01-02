# 🔐 Secure File Transfer Application Using Encryption

## 📋 Project Overview

A comprehensive academic project demonstrating secure file transfer between two endpoints using **AES-256 encryption**. This application ensures data confidentiality by encrypting files before transmission and requiring the correct secret key for decryption.

---

## 🎯 Project Objectives

✅ Understand secure file transfer concepts  
✅ Implement encryption and decryption using cryptography  
✅ Demonstrate data confidentiality in information security  
✅ Prevent unauthorized access using secret keys  
✅ Show the consequences of using incorrect decryption keys

---

## 🧠 Information Security Concepts Covered

### 1. **Cryptography Fundamentals**
- Understanding encryption and decryption processes
- Key-based security mechanisms

### 2. **Symmetric Key Encryption**
- Same key used for both encryption and decryption
- AES (Advanced Encryption Standard) implementation

### 3. **AES-256 Encryption**
- 256-bit key length for strong security
- CBC (Cipher Block Chaining) mode
- IV (Initialization Vector) for enhanced security

### 4. **Secure Data Transmission**
- Socket-based network communication
- Encrypted data transfer over network
- Protection against eavesdropping

### 5. **Data Confidentiality**
- Files remain unreadable without correct key
- Demonstrates unauthorized access prevention
- Shows importance of key management

---

## 🛠 Technical Architecture

### Components

```
┌─────────────────┐                    ┌─────────────────┐
│  SENDER APP     │                    │  RECEIVER APP   │
│                 │                    │                 │
│ 1. Select File  │                    │ 1. Start Listen │
│ 2. Enter Key    │   Encrypted Data   │ 2. Receive File │
│ 3. Encrypt      │ ─────────────────> │ 3. Enter Key    │
│ 4. Send         │   (localhost:5000) │ 4. Decrypt      │
└─────────────────┘                    └─────────────────┘
```

### Technology Stack

| Component | Technology |
|-----------|-----------|
| **Language** | Python 3.x |
| **Encryption** | cryptography library (Fernet, AES) |
| **Network** | socket programming |
| **GUI** | Tkinter |
| **Hashing** | SHA-256 |

---

## 📦 Installation & Setup

### Prerequisites

```bash
Python 3.7 or higher
pip (Python package installer)
```

### Step 1: Install Required Libraries

```bash
pip install cryptography
```

> **Note:** Tkinter usually comes pre-installed with Python. If not:
> - **Ubuntu/Debian:** `sudo apt-get install python3-tk`
> - **macOS:** Tkinter is included with Python
> - **Windows:** Tkinter is included with Python

### Step 2: Download Project Files

Ensure you have both files in the same directory:
- `sender.py` - Sender application
- `receiver.py` - Receiver application

---

## 🚀 How to Run

### Step 1: Start the Receiver Application (FIRST)

```bash
python receiver.py
```

1. Click **"🎧 Start Listening"** button
2. Application will wait for incoming file transfers
3. Status will show: "Listening on port 5000..."

### Step 2: Start the Sender Application

```bash
python sender.py
```

1. Click **"📁 Select File"** to choose a file
2. Enter a **secret encryption key** (minimum 6 characters recommended)
3. Click **"🔒 Encrypt File"**
4. Click **"📤 Send File"**

### Step 3: Decrypt on Receiver Side

1. After file is received, enter the **SAME secret key** used by sender
2. Click **"🔓 Decrypt File"**
3. Choose where to save the decrypted file
4. File will be successfully decrypted if key is correct

---

## 🔍 Understanding the Encryption Process

### Sender Side - Encryption

```
Original File
    ↓
Read File Data
    ↓
User enters Secret Key
    ↓
Derive 256-bit Key using SHA-256
    ↓
Generate Random IV (16 bytes)
    ↓
Apply PKCS7 Padding
    ↓
Encrypt using AES-256-CBC
    ↓
Combine: [IV + Encrypted Data]
    ↓
Send over Network
```

### Receiver Side - Decryption

```
Receive [IV + Encrypted Data]
    ↓
User enters Secret Key
    ↓
Derive 256-bit Key using SHA-256
    ↓
Extract IV (first 16 bytes)
    ↓
Decrypt using AES-256-CBC
    ↓
Remove PKCS7 Padding
    ↓
Save Decrypted File
    ↓
✓ Success (if correct key)
❌ Corrupted/Failed (if wrong key)
```

---

## 🔑 Key Security Concepts Demonstrated

### 1. **Symmetric Encryption**
- Both sender and receiver must have the same secret key
- Key must be shared through a secure channel (not over the network)

### 2. **Key Derivation**
- User password is hashed using SHA-256 to create a consistent 256-bit key
- Same password always produces the same key

### 3. **Initialization Vector (IV)**
- Random 16-byte value generated for each encryption
- Ensures same file encrypted twice produces different ciphertext
- Sent along with encrypted data (IV is not secret)

### 4. **Padding**
- PKCS7 padding ensures data fits AES block size (16 bytes)
- Automatically added before encryption
- Automatically removed after decryption

### 5. **Confidentiality**
- Without the correct key, encrypted data is meaningless
- Even with partial key knowledge, decryption fails

---

## ⚠️ What Happens with Wrong Key?

### Scenario: Receiver uses incorrect key

```python
Correct Key: "MySecretPassword123"
Wrong Key:   "WrongPassword456"
```

**Result:**
1. Decryption process will fail
2. Error message: "DECRYPTION FAILED"
3. If somehow decrypted, data will be corrupted garbage
4. File will be unreadable

**Why?**
- AES decryption with wrong key produces random-looking data
- Padding removal fails (ValueError)
- Original data structure is completely lost

This demonstrates the security principle: **Only authorized parties with the correct key can access the data.**

---

## 📊 Testing Scenarios

### Test 1: Successful Transfer with Correct Key
1. **Sender:** Select test.txt, key = "SecureKey123", encrypt, send
2. **Receiver:** Enter key = "SecureKey123", decrypt
3. **Expected:** ✅ File decrypts successfully, content is readable

### Test 2: Failed Decryption with Wrong Key
1. **Sender:** Select test.txt, key = "SecureKey123", encrypt, send
2. **Receiver:** Enter key = "WrongKey456", decrypt
3. **Expected:** ❌ Decryption fails with error message

### Test 3: Different File Types
1. Test with various file types:
   - Text files (.txt)
   - Images (.jpg, .png)
   - Documents (.pdf, .docx)
   - Executables (.exe)
2. **Expected:** ✅ All file types encrypt and decrypt correctly with matching keys

### Test 4: Large File Transfer
1. Test with files of varying sizes (1KB to 10MB)
2. **Expected:** ✅ Application handles all sizes successfully

---

## 📝 Code Structure

### sender.py
```
├── SenderApplication (Class)
│   ├── __init__() - Initialize GUI
│   ├── create_widgets() - Build interface
│   ├── select_file() - File selection dialog
│   ├── derive_key_from_password() - Key derivation
│   ├── encrypt_file() - AES encryption logic
│   └── send_file() - Socket transmission
```

### receiver.py
```
├── ReceiverApplication (Class)
│   ├── __init__() - Initialize GUI
│   ├── create_widgets() - Build interface
│   ├── start_listening() - Start server
│   ├── listen_for_connections() - Accept connections
│   ├── derive_key_from_password() - Key derivation
│   └── decrypt_file() - AES decryption logic
```

---

## 🔒 Security Best Practices Demonstrated

1. **✅ Strong Encryption:** AES-256 is industry-standard
2. **✅ Random IV:** Each encryption uses unique IV
3. **✅ Key Derivation:** SHA-256 hashing of passwords
4. **✅ Secure Key Handling:** Keys never transmitted
5. **✅ Error Handling:** Proper validation and error messages
6. **✅ No Plaintext Storage:** Files encrypted before transmission

---

## 🎓 Academic Evaluation Points

### Information Security Concepts (40%)
- ✅ Demonstrates symmetric encryption
- ✅ Shows importance of key confidentiality
- ✅ Proves unauthorized access prevention
- ✅ Illustrates cryptographic principles

### Technical Implementation (30%)
- ✅ Clean, well-commented code
- ✅ Proper error handling
- ✅ User-friendly GUI
- ✅ Functional encryption/decryption

### Documentation (20%)
- ✅ Clear README with instructions
- ✅ Code comments explaining concepts
- ✅ Architecture diagrams
- ✅ Testing scenarios

### Demonstration (10%)
- ✅ Successfully runs on localhost
- ✅ Clear demonstration of security concepts
- ✅ Shows both success and failure cases

---

## 🐛 Troubleshooting

### Issue: "Connection Refused" error
**Solution:** Make sure to start the **Receiver** application BEFORE the Sender

### Issue: "Module not found" error
**Solution:** Install cryptography library:
```bash
pip install cryptography
```

### Issue: "Decryption Failed" with correct key
**Solution:** Ensure both sender and receiver use EXACTLY the same key (case-sensitive)

### Issue: GUI doesn't appear
**Solution:** Ensure Tkinter is installed:
```bash
python -m tkinter
```

---

## 🌟 Key Features

- ✅ **User-Friendly GUI:** Simple, intuitive interface
- ✅ **Strong Encryption:** AES-256 bit encryption
- ✅ **Real-time Status:** Progress updates during operations
- ✅ **Error Prevention:** Input validation and clear error messages
- ✅ **Security Demonstration:** Shows effects of wrong key usage
- ✅ **Cross-Platform:** Works on Windows, macOS, Linux
- ✅ **Well-Documented:** Extensive comments in code

---

## 📚 Learning Outcomes

After completing this project, students will understand:

1. **How encryption protects data** during transmission
2. **Why key management** is crucial in cryptography
3. **How AES encryption** works in practice
4. **The role of IVs and padding** in block ciphers
5. **Network communication basics** using sockets
6. **The importance of secure channels** for key exchange

---

## 🔮 Future Enhancements

Possible improvements for advanced students:

1. **Asymmetric Encryption:** Add RSA for key exchange
2. **Digital Signatures:** Verify file integrity and sender identity
3. **Multi-Client Support:** Allow multiple receivers
4. **File Compression:** Compress before encryption
5. **Progress Bar:** Show upload/download progress
6. **Cloud Storage:** Integrate with cloud services
7. **Mobile App:** Create Android/iOS version

---

## 📖 References

- **AES Encryption:** [NIST FIPS 197](https://csrc.nist.gov/publications/detail/fips/197/final)
- **Cryptography Library:** [Python Cryptography Docs](https://cryptography.io/)
- **Socket Programming:** [Python Socket Docs](https://docs.python.org/3/library/socket.html)
- **Information Security:** Standard textbooks on cryptography

---

## 👥 Project Information

**Course:** Information Security  
**Topic:** Secure File Transfer with Encryption  
**Language:** Python 3.x  
**Difficulty:** Intermediate  
**Time Required:** 2-3 hours to understand and run

---

## ✅ Project Checklist

Before submission, ensure:

- [ ] Both applications run without errors
- [ ] Encryption works correctly
- [ ] Decryption succeeds with correct key
- [ ] Decryption fails with incorrect key
- [ ] Code is well-commented
- [ ] README is complete
- [ ] Tested with multiple file types
- [ ] Screenshots/demo prepared

---

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section above
2. Review code comments for understanding
3. Consult your instructor
4. Review Python cryptography documentation

---

## 📄 License

This project is for educational purposes only.

---

**🎓 Good luck with your project presentation!**
