import os

source_png = r"C:\Users\Surya\Pictures\sample.png"
copy_png = r"C:\Users\Surya\Pictures\sample_copy.png"
renamed_png = r"C:\Users\Surya\Pictures\final_sample.png"

with open(source_png, "rb") as src:
    data = src.read()

with open(copy_png, "wb") as dst:
    dst.write(data)

os.rename(copy_png, renamed_png)
print("Saved as:", renamed_png)