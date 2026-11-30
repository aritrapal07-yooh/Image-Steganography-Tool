
import tkinter as tk
from tkinter import filedialog, messagebox
from encoder import encode_image
from decoder import decode_image


class SteganographyApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Steganography Tool")
        self.root.geometry("600x500")
        self.root.configure(bg="#172033")
        self.image_path = ""

        tk.Label(
            root, text="IMAGE STEGANOGRAPHY TOOL",
            font=("Arial", 19, "bold"),
            bg="#172033", fg="white"
        ).pack(pady=20)

        tk.Button(
            root, text="Select Image",
            command=self.select_image,
            width=25
        ).pack(pady=10)

        self.image_label = tk.Label(
            root, text="No image selected",
            bg="#172033", fg="white"
        )
        self.image_label.pack()

        tk.Label(
            root, text="Enter Secret Message",
            bg="#172033", fg="white"
        ).pack(pady=10)

        self.message = tk.Text(root, height=5, width=55)
        self.message.pack()

        tk.Button(
            root, text="HIDE MESSAGE",
            command=self.hide_message,
            bg="#16834a", fg="white",
            width=25
        ).pack(pady=15)

        tk.Button(
            root, text="EXTRACT MESSAGE",
            command=self.extract_message,
            bg="#2463a5", fg="white",
            width=25
        ).pack(pady=5)

        tk.Button(
            root, text="EXIT",
            command=root.destroy,
            width=25
        ).pack(pady=10)

    def select_image(self):
        path = filedialog.askopenfilename(
            filetypes=[
                ("Image Files", "*.png *.bmp")
            ]
        )

        if path:
            self.image_path = path
            self.image_label.config(
                text="Selected: " + path.split("/")[-1]
            )

    def hide_message(self):
        if not self.image_path:
            messagebox.showerror(
                "Error", "Please select an image."
            )
            return

        secret = self.message.get("1.0", tk.END).strip()

        if not secret:
            messagebox.showerror(
                "Error", "Enter a secret message."
            )
            return

        output = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")]
        )

        if output:
            success, result = encode_image(
                self.image_path, secret, output
            )

            if success:
                messagebox.showinfo("Success", result)
            else:
                messagebox.showerror("Error", result)

    def extract_message(self):
        path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.png *.bmp")]
        )

        if path:
            success, result = decode_image(path)

            if success:
                self.message.delete("1.0", tk.END)
                self.message.insert(tk.END, result)
                messagebox.showinfo(
                    "Extracted", "Message extracted successfully!"
                )
            else:
                messagebox.showerror("Error", result)


if __name__ == "__main__":
    root = tk.Tk()
    app = SteganographyApp(root)
    root.mainloop()

