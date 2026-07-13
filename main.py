import qrcode
url = input("Enter Your URL: ").strip()
file_path = "C:\\Users\\DELL\\OneDrive\\Desktop\\Create-Qr\\images"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_path + "\\qrcode.png")