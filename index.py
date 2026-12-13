
import qrcode

data = input("Write your data here: ").strip()

if not data:
    print("Data cannot be empty!")
    exit()

name = input("Write your file name here: ").strip()
form = input("Write your file format (without .): ").lower().strip()

if not name:
    print("File name cannot be empty!")

elif form in ["png", "bmp", "jpeg", "jpg"]:

    img = qrcode.make(data)

    if form in ["jpeg", "jpg"]:
        img = img.convert("RGB")

    img.save(f"{name}.{form}")

    print("Finished!")

    img.show()

else:
    print("Invalid format!")
