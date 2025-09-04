import qrcode
print("Welcome to QR  Code Generator")
text=input("Enter your text here:")

img = qrcode.make(text)
img.save('Hello.png')