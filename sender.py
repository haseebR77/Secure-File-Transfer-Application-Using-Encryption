"""
Secure File Transfer - SENDER APPLICATION
==========================================
This application encrypts a file using AES encryption and sends it to the receiver.

Information Security Concepts Demonstrated:
- Symmetric Key Encryption (AES-256)
- Data Confidentiality
- Secure File Transfer
- Key-based Authentication

Author: Secure File Transfer Project
Date: 2026
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import socket
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import hashlib


class SenderApplication:
    """
    Sender Application Class
    Handles file selection, encryption, and transmission
    """
    
    def __init__(self, root):
        """Initialize the sender application GUI"""
        self.root = root
        self.root.title("🔐 Secure File Transfer - SENDER")
        self.root.geometry("600x500")
        self.root.configure(bg="#2c3e50")
        
        # Variables to store file information
        self.selected_file_path = None
        self.encrypted_data = None
        
        # Create GUI components
        self.create_widgets()
        
    def create_widgets(self):
        """Create and layout all GUI components"""
        
        # Title Label
        title_label = tk.Label(
            self.root,
            text="SENDER - Secure File Transfer",
            font=("Arial", 20, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        title_label.pack(pady=20)
        
        # Instruction Frame
        instruction_frame = tk.Frame(self.root, bg="#34495e", padx=20, pady=15)
        instruction_frame.pack(fill="x", padx=20, pady=10)
        
        instruction_text = (
            "📋 Instructions:\n"
            "1. Select a file to send\n"
            "2. Enter a secret encryption key\n"
            "3. Click 'Encrypt File'\n"
            "4. Click 'Send File' to transfer"
        )
        
        instruction_label = tk.Label(
            instruction_frame,
            text=instruction_text,
            font=("Arial", 10),
            bg="#34495e",
            fg="white",
            justify="left"
        )
        instruction_label.pack()
        
        # File Selection Frame
        file_frame = tk.Frame(self.root, bg="#2c3e50")
        file_frame.pack(pady=15)
        
        select_btn = tk.Button(
            file_frame,
            text="📁 Select File",
            command=self.select_file,
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        select_btn.pack()
        
        self.file_label = tk.Label(
            self.root,
            text="No file selected",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        self.file_label.pack()
        
        # Secret Key Frame
        key_frame = tk.Frame(self.root, bg="#2c3e50")
        key_frame.pack(pady=20)
        
        key_label = tk.Label(
            key_frame,
            text="🔑 Secret Encryption Key:",
            font=("Arial", 11, "bold"),
            bg="#2c3e50",
            fg="white"
        )
        key_label.pack()
        
        self.key_entry = tk.Entry(
            key_frame,
            font=("Arial", 12),
            width=30,
            show="*"
        )
        self.key_entry.pack(pady=5)
        
        # Show/Hide Key Button
        self.show_key_var = tk.BooleanVar()
        show_key_check = tk.Checkbutton(
            key_frame,
            text="Show Key",
            variable=self.show_key_var,
            command=self.toggle_key_visibility,
            bg="#2c3e50",
            fg="white",
            selectcolor="#34495e"
        )
        show_key_check.pack()
        
        # Action Buttons Frame
        button_frame = tk.Frame(self.root, bg="#2c3e50")
        button_frame.pack(pady=20)
        
        self.encrypt_btn = tk.Button(
            button_frame,
            text="🔒 Encrypt File",
            command=self.encrypt_file,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=15,
            pady=10,
            cursor="hand2",
            state="disabled"
        )
        self.encrypt_btn.grid(row=0, column=0, padx=10)
        
        self.send_btn = tk.Button(
            button_frame,
            text="📤 Send File",
            command=self.send_file,
            font=("Arial", 12, "bold"),
            bg="#e74c3c",
            fg="white",
            padx=15,
            pady=10,
            cursor="hand2",
            state="disabled"
        )
        self.send_btn.grid(row=0, column=1, padx=10)
        
        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Status: Ready",
            font=("Arial", 10, "italic"),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        self.status_label.pack(pady=10)
        
        # Information Box
        info_frame = tk.Frame(self.root, bg="#34495e", padx=15, pady=10)
        info_frame.pack(fill="x", padx=20, pady=10)
        
        info_text = (
            "ℹ️ Security Note: Both sender and receiver must use "
            "the SAME secret key for successful decryption."
        )
        
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=("Arial", 9),
            bg="#34495e",
            fg="#f39c12",
            wraplength=500
        )
        info_label.pack()
    
    def select_file(self):
        """
        Open file dialog to select a file for encryption and transmission
        """
        file_path = filedialog.askopenfilename(
            title="Select File to Send",
            filetypes=[("All Files", "*.*")]
        )
        
        if file_path:
            self.selected_file_path = file_path
            file_name = os.path.basename(file_path)
            file_size = os.path.getsize(file_path)
            
            # Display file information
            self.file_label.config(
                text=f"Selected: {file_name} ({file_size} bytes)"
            )
            
            # Enable encrypt button
            self.encrypt_btn.config(state="normal")
            self.status_label.config(text="Status: File selected. Enter key and encrypt.")
    
    def toggle_key_visibility(self):
        """Toggle password visibility in the key entry field"""
        if self.show_key_var.get():
            self.key_entry.config(show="")
        else:
            self.key_entry.config(show="*")
    
    def derive_key_from_password(self, password):
        """
        Derive a 256-bit encryption key from the user's password
        
        Security Concept: Key Derivation
        - Uses SHA-256 hash function to create a fixed-length key
        - Ensures the key is always 32 bytes (256 bits) for AES-256
        
        Args:
            password (str): User's secret key/password
            
        Returns:
            bytes: 32-byte encryption key
        """
        # Convert password to bytes and hash it using SHA-256
        return hashlib.sha256(password.encode()).digest()
    
    def encrypt_file(self):
        """
        Encrypt the selected file using AES-256 encryption
        
        Encryption Process:
        1. Read the original file data
        2. Derive encryption key from password
        3. Generate random IV (Initialization Vector)
        4. Apply PKCS7 padding to data
        5. Encrypt using AES-256 in CBC mode
        6. Combine IV + encrypted data for transmission
        """
        # Validate inputs
        if not self.selected_file_path:
            messagebox.showerror("Error", "Please select a file first!")
            return
        
        secret_key = self.key_entry.get()
        
        if not secret_key:
            messagebox.showerror("Error", "Please enter a secret encryption key!")
            return
        
        if len(secret_key) < 6:
            messagebox.showwarning(
                "Weak Key",
                "Key should be at least 6 characters for better security!"
            )
            return
        
        try:
            # Update status
            self.status_label.config(text="Status: Encrypting file...")
            self.root.update()
            
            # Read the original file
            with open(self.selected_file_path, 'rb') as file:
                file_data = file.read()
            
            # Derive 256-bit key from the password
            encryption_key = self.derive_key_from_password(secret_key)
            
            # Generate random IV (Initialization Vector) - 16 bytes for AES
            # IV ensures same plaintext encrypted with same key produces different ciphertext
            iv = os.urandom(16)
            
            # Create AES cipher in CBC (Cipher Block Chaining) mode
            cipher = Cipher(
                algorithms.AES(encryption_key),
                modes.CBC(iv),
                backend=default_backend()
            )
            encryptor = cipher.encryptor()
            
            # Apply PKCS7 padding to ensure data is multiple of block size (16 bytes)
            padder = padding.PKCS7(128).padder()
            padded_data = padder.update(file_data) + padder.finalize()
            
            # Encrypt the padded data
            encrypted_data = encryptor.update(padded_data) + encryptor.finalize()
            
            # Store IV + encrypted data (receiver needs IV to decrypt)
            self.encrypted_data = iv + encrypted_data
            
            # Get original filename
            self.original_filename = os.path.basename(self.selected_file_path)
            
            # Update UI
            self.status_label.config(text="Status: File encrypted successfully! ✓")
            self.send_btn.config(state="normal")
            
            messagebox.showinfo(
                "Success",
                f"File encrypted successfully!\n\n"
                f"Original size: {len(file_data)} bytes\n"
                f"Encrypted size: {len(self.encrypted_data)} bytes\n\n"
                f"Ready to send!"
            )
            
        except Exception as e:
            messagebox.showerror("Encryption Error", f"Failed to encrypt file:\n{str(e)}")
            self.status_label.config(text="Status: Encryption failed!")
    
    def send_file(self):
        """
        Send the encrypted file to the receiver using socket communication
        
        Network Communication Process:
        1. Connect to receiver on localhost:5000
        2. Send filename length and filename
        3. Send encrypted data length
        4. Send encrypted data in chunks
        """
        if not self.encrypted_data:
            messagebox.showerror("Error", "Please encrypt the file first!")
            return
        
        try:
            # Update status
            self.status_label.config(text="Status: Connecting to receiver...")
            self.root.update()
            
            # Create socket connection
            client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            
            # Connect to receiver (localhost, port 5000)
            HOST = '127.0.0.1'  # localhost
            PORT = 5000
            
            client_socket.connect((HOST, PORT))
            
            self.status_label.config(text="Status: Sending file...")
            self.root.update()
            
            # Send filename first
            filename_bytes = self.original_filename.encode()
            client_socket.send(len(filename_bytes).to_bytes(4, 'big'))
            client_socket.send(filename_bytes)
            
            # Send encrypted data length
            data_length = len(self.encrypted_data)
            client_socket.send(data_length.to_bytes(8, 'big'))
            
            # Send encrypted data
            client_socket.sendall(self.encrypted_data)
            
            # Close connection
            client_socket.close()
            
            # Update status
            self.status_label.config(text="Status: File sent successfully! ✓")
            
            messagebox.showinfo(
                "Success",
                f"File sent successfully!\n\n"
                f"Filename: {self.original_filename}\n"
                f"Size: {data_length} bytes\n\n"
                f"The receiver must use the SAME secret key to decrypt."
            )
            
        except ConnectionRefusedError:
            messagebox.showerror(
                "Connection Error",
                "Could not connect to receiver!\n\n"
                "Make sure the RECEIVER application is running first."
            )
            self.status_label.config(text="Status: Connection failed!")
            
        except Exception as e:
            messagebox.showerror("Transfer Error", f"Failed to send file:\n{str(e)}")
            self.status_label.config(text="Status: Transfer failed!")


def main():
    """Main function to run the sender application"""
    root = tk.Tk()
    app = SenderApplication(root)
    root.mainloop()


if __name__ == "__main__":
    main()
