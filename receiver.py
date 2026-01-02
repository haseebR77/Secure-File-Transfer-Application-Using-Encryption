"""
Secure File Transfer - RECEIVER APPLICATION
============================================
This application receives encrypted files and decrypts them using the correct secret key.

Information Security Concepts Demonstrated:
- Symmetric Key Decryption (AES-256)
- Data Integrity
- Key-based Authentication
- Unauthorized Access Prevention

Author: Secure File Transfer Project
Date: 2026
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import socket
import threading
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import hashlib


class ReceiverApplication:
    """
    Receiver Application Class
    Handles receiving encrypted files and decrypting them
    """
    
    def __init__(self, root):
        """Initialize the receiver application GUI"""
        self.root = root
        self.root.title("🔐 Secure File Transfer - RECEIVER")
        self.root.geometry("600x550")
        self.root.configure(bg="#2c3e50")
        
        # Variables to store received data
        self.received_encrypted_data = None
        self.received_filename = None
        self.server_socket = None
        self.is_listening = False
        
        # Create GUI components
        self.create_widgets()
        
    def create_widgets(self):
        """Create and layout all GUI components"""
        
        # Title Label
        title_label = tk.Label(
            self.root,
            text="RECEIVER - Secure File Transfer",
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
            "1. Click 'Start Listening' to wait for files\n"
            "2. Sender will transfer the encrypted file\n"
            "3. Enter the SAME secret key used by sender\n"
            "4. Click 'Decrypt File' to decrypt and save"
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
        
        # Server Control Frame
        server_frame = tk.Frame(self.root, bg="#2c3e50")
        server_frame.pack(pady=15)
        
        self.listen_btn = tk.Button(
            server_frame,
            text="🎧 Start Listening",
            command=self.start_listening,
            font=("Arial", 12, "bold"),
            bg="#3498db",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2"
        )
        self.listen_btn.pack()
        
        self.server_status_label = tk.Label(
            self.root,
            text="Server Status: Not listening",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        self.server_status_label.pack()
        
        # Received File Info
        self.file_info_label = tk.Label(
            self.root,
            text="No file received yet",
            font=("Arial", 10),
            bg="#2c3e50",
            fg="#ecf0f1"
        )
        self.file_info_label.pack(pady=10)
        
        # Secret Key Frame
        key_frame = tk.Frame(self.root, bg="#2c3e50")
        key_frame.pack(pady=20)
        
        key_label = tk.Label(
            key_frame,
            text="🔑 Secret Decryption Key:",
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
        
        # Decrypt Button
        self.decrypt_btn = tk.Button(
            self.root,
            text="🔓 Decrypt File",
            command=self.decrypt_file,
            font=("Arial", 12, "bold"),
            bg="#27ae60",
            fg="white",
            padx=20,
            pady=10,
            cursor="hand2",
            state="disabled"
        )
        self.decrypt_btn.pack(pady=20)
        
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
            "⚠️ Security Warning: If you enter the WRONG key, "
            "the decrypted file will be corrupted and unreadable. "
            "Only the correct key will properly decrypt the file."
        )
        
        info_label = tk.Label(
            info_frame,
            text=info_text,
            font=("Arial", 9),
            bg="#34495e",
            fg="#e74c3c",
            wraplength=500
        )
        info_label.pack()
    
    def toggle_key_visibility(self):
        """Toggle password visibility in the key entry field"""
        if self.show_key_var.get():
            self.key_entry.config(show="")
        else:
            self.key_entry.config(show="*")
    
    def start_listening(self):
        """
        Start the server socket to listen for incoming file transfers
        Runs in a separate thread to prevent GUI freezing
        """
        if self.is_listening:
            messagebox.showinfo("Info", "Already listening for connections!")
            return
        
        # Start listening in a separate thread
        listen_thread = threading.Thread(target=self.listen_for_connections, daemon=True)
        listen_thread.start()
        
        # Update UI
        self.listen_btn.config(state="disabled")
        self.server_status_label.config(text="Server Status: Listening on port 5000...")
        self.status_label.config(text="Status: Waiting for file transfer...")
    
    def listen_for_connections(self):
        """
        Listen for incoming connections and receive encrypted file
        
        Network Communication Process:
        1. Create server socket on port 5000
        2. Wait for sender connection
        3. Receive filename
        4. Receive encrypted data
        5. Store for decryption
        """
        try:
            # Create server socket
            self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            
            HOST = '127.0.0.1'  # localhost
            PORT = 5000
            
            self.server_socket.bind((HOST, PORT))
            self.server_socket.listen(1)
            
            self.is_listening = True
            
            # Wait for connection
            conn, addr = self.server_socket.accept()
            
            # Update status
            self.status_label.config(text="Status: Receiving file...")
            
            # Receive filename length and filename
            filename_length = int.from_bytes(conn.recv(4), 'big')
            self.received_filename = conn.recv(filename_length).decode()
            
            # Receive data length
            data_length = int.from_bytes(conn.recv(8), 'big')
            
            # Receive encrypted data
            self.received_encrypted_data = b''
            while len(self.received_encrypted_data) < data_length:
                chunk = conn.recv(4096)
                if not chunk:
                    break
                self.received_encrypted_data += chunk
            
            # Close connection
            conn.close()
            self.server_socket.close()
            
            # Update UI (must be done in main thread)
            self.root.after(0, self.update_ui_after_receive)
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror(
                "Receive Error",
                f"Failed to receive file:\n{str(e)}"
            ))
            self.root.after(0, lambda: self.status_label.config(
                text="Status: Receive failed!"
            ))
    
    def update_ui_after_receive(self):
        """Update UI after file is received (called in main thread)"""
        self.file_info_label.config(
            text=f"Received: {self.received_filename} ({len(self.received_encrypted_data)} bytes - encrypted)"
        )
        self.decrypt_btn.config(state="normal")
        self.status_label.config(text="Status: File received! Enter key and decrypt.")
        
        messagebox.showinfo(
            "File Received",
            f"Encrypted file received successfully!\n\n"
            f"Filename: {self.received_filename}\n"
            f"Size: {len(self.received_encrypted_data)} bytes\n\n"
            f"Enter the secret key to decrypt."
        )
    
    def derive_key_from_password(self, password):
        """
        Derive a 256-bit decryption key from the user's password
        
        Security Concept: Key Derivation
        - Must use the SAME method as sender
        - Uses SHA-256 hash function
        
        Args:
            password (str): User's secret key/password
            
        Returns:
            bytes: 32-byte decryption key
        """
        return hashlib.sha256(password.encode()).digest()
    
    def decrypt_file(self):
        """
        Decrypt the received file using the provided secret key
        
        Decryption Process:
        1. Extract IV from beginning of encrypted data
        2. Derive decryption key from password
        3. Decrypt using AES-256 in CBC mode
        4. Remove PKCS7 padding
        5. Save decrypted file
        
        Security Note:
        - If wrong key is used, decryption will fail or produce corrupted data
        - This demonstrates the importance of key confidentiality
        """
        if not self.received_encrypted_data:
            messagebox.showerror("Error", "No encrypted file received yet!")
            return
        
        secret_key = self.key_entry.get()
        
        if not secret_key:
            messagebox.showerror("Error", "Please enter the secret decryption key!")
            return
        
        try:
            # Update status
            self.status_label.config(text="Status: Decrypting file...")
            self.root.update()
            
            # Extract IV (first 16 bytes) and encrypted data
            iv = self.received_encrypted_data[:16]
            encrypted_data = self.received_encrypted_data[16:]
            
            # Derive decryption key from password
            decryption_key = self.derive_key_from_password(secret_key)
            
            # Create AES cipher for decryption
            cipher = Cipher(
                algorithms.AES(decryption_key),
                modes.CBC(iv),
                backend=default_backend()
            )
            decryptor = cipher.decryptor()
            
            # Decrypt the data
            decrypted_padded_data = decryptor.update(encrypted_data) + decryptor.finalize()
            
            # Remove PKCS7 padding
            unpadder = padding.PKCS7(128).unpadder()
            decrypted_data = unpadder.update(decrypted_padded_data) + unpadder.finalize()
            
            # Ask user where to save the decrypted file
            save_path = filedialog.asksaveasfilename(
                title="Save Decrypted File As",
                initialfile=f"decrypted_{self.received_filename}",
                defaultextension=".*",
                filetypes=[("All Files", "*.*")]
            )
            
            if save_path:
                # Save the decrypted file
                with open(save_path, 'wb') as file:
                    file.write(decrypted_data)
                
                # Update status
                self.status_label.config(text="Status: File decrypted successfully! ✓")
                
                messagebox.showinfo(
                    "Success",
                    f"File decrypted successfully!\n\n"
                    f"Original filename: {self.received_filename}\n"
                    f"Saved as: {os.path.basename(save_path)}\n"
                    f"Decrypted size: {len(decrypted_data)} bytes\n\n"
                    f"✓ The correct key was used!"
                )
                
                # Reset for next file
                self.reset_receiver()
            
        except ValueError as e:
            # This typically happens with wrong key or corrupted data
            messagebox.showerror(
                "Decryption Failed",
                "❌ DECRYPTION FAILED!\n\n"
                "Possible reasons:\n"
                "• Wrong secret key entered\n"
                "• File was corrupted during transmission\n"
                "• Invalid encrypted data\n\n"
                "The decrypted data would be unreadable garbage.\n\n"
                "Technical error: Invalid padding or decryption error"
            )
            self.status_label.config(text="Status: Decryption failed - Wrong key!")
            
        except Exception as e:
            messagebox.showerror(
                "Decryption Error",
                f"Failed to decrypt file:\n{str(e)}\n\n"
                f"This usually means the wrong key was used."
            )
            self.status_label.config(text="Status: Decryption error!")
    
    def reset_receiver(self):
        """Reset the receiver to accept new files"""
        self.received_encrypted_data = None
        self.received_filename = None
        self.is_listening = False
        self.listen_btn.config(state="normal")
        self.decrypt_btn.config(state="disabled")
        self.file_info_label.config(text="No file received yet")
        self.server_status_label.config(text="Server Status: Not listening")
        self.status_label.config(text="Status: Ready for new file")
        self.key_entry.delete(0, tk.END)


def main():
    """Main function to run the receiver application"""
    root = tk.Tk()
    app = ReceiverApplication(root)
    root.mainloop()


if __name__ == "__main__":
    main()
