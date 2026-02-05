import qrcode

data = "https://www.google.com"  # put anything you want here

img = qrcode.make(data)
img.save("my_qr.png")

print("QR Code created successfully!")
