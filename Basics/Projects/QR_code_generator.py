# import qrcode
#
# data = input("Enter the URL to generate QR code: ").strip()
# filename = input("Enter file name: ").strip()
# qr = qrcode.QRCode()   # Create the object
# qr.add_data(data)      # Now this works
# qr.make(fit=True)
# image = qrcode.make(fill_color="white", background_color="black")
# image.save(filename)
# print(f"QR code saved as {filename}")
#
import qrcode

data = input("Enter the URL to generate QR code: ").strip()

qr = qrcode.QRCode()   # Create the object
qr.add_data(data)      # Now this works
qr.make(fit=True)

img = qr.make_image(fill_color="black", back_color="white")
img.save("qrcode.png")