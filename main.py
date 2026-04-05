import qrcode

data=input('Enter the text of the url :').strip()
filename=input("Enter the filename: ").strip()
qr=qrcode.QRCode(box_size=10,border=4)
qr.add_data(data)
image=qr.make_image(fill_color='Black',back_color='White')
image.save(filename)
print(f"Print QR code as {filename}")