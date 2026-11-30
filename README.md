# Image Steganography Tool

## Project Overview

The Image Steganography Tool is a Python-based application that hides secret text messages inside digital images using the Least Significant Bit (LSB) technique.

It provides a graphical user interface (GUI) that allows users to encode and decode hidden messages easily.

## Objectives

- Understand image steganography.
- Implement the LSB technique.
- Hide secret text inside images.
- Extract hidden messages from encoded images.
- Develop a user-friendly GUI using Tkinter.

## Features

- Hide secret messages inside images.
- Extract hidden messages from encoded images.
- Simple graphical user interface.
- Image selection and output saving.
- PNG and BMP input support.
- Message capacity validation.

## Technologies Used

- Python 3
- Pillow (PIL)
- Tkinter
- Image Steganography
- LSB Algorithm

## Project Structure

```text
Steganography-Tool/
│
├── images/
│   ├── sample.png
│   └── hidden.png
│
├── main.py
├── encoder.py
├── decoder.py
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

Navigate to the project directory:

```bash
cd Steganography-Tool
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install Tkinter if required:

```bash
sudo apt install python3-tk -y
```

## Run the Project

```bash
python3 main.py
```

## How It Works

### Encoding

1. Select an image.
2. Enter a secret text message.
3. Select the output location.
4. The application embeds the message into image pixels.
5. Save the encoded PNG image.

### Decoding

1. Select the encoded image.
2. Extract the hidden message.
3. View the recovered text.

## Algorithm

This project uses the Least Significant Bit (LSB) technique to store message bits in image pixel values.

## Limitations

- JPEG compression can destroy hidden data.
- The project does not encrypt messages.
- Large messages require larger images.
- PNG is recommended for encoded output.

## Author

**Arti Pal**

Cyber Crime Investigator and Fraud Analyser

## Disclaimer

This project is developed for educational and cybersecurity learning purposes only.
