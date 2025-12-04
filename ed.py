
from cryptography.fernet import Fernet
key = Fernet.generate_key()
key
Fernet = Fernet(key)
with open ('key.key','wb') as fileKey:
    fileKey.write(key)
# Audio
with open ('audio.mp3','rb') as audio:
    originalAudioFile = audio.read()
encrypted = Fernet.encrypt(originalAudioFile)
with open ('encrypted_audio.mp3','wb') as file:
    file.write(encrypted)
with open ('encrypted_audio.mp3','rb') as audio:
    encrypted_audio = audio.read()
decrypted = Fernet.decrypt(encrypted_audio)
with open ('decrypted_audio.mp3','wb') as file:
    file.write(decrypted)

# Image
with open ('th.jpg','rb') as png:
    originalPngFile = png.read()
encryptedpng = Fernet.encrypt(originalPngFile)
with open ('encrypted_png.png','wb') as file:
    file.write(encryptedpng)
with open ('encrypted_png.png','rb') as file:
    encrypted_png = file.read()
decrypted = Fernet.decrypt(encrypted_png)
with open ('decrypted_png.png','wb') as file:
    file.write(decrypted)



# Vedio

with open ('vedio.mp4','rb') as vedio:
    originalvedioFile = vedio.read()
encryptedvedio = Fernet.encrypt(originalvedioFile)

with open ('encrypted_vedio.mp4','wb') as file:
    file.write(encryptedvedio)

with open ('encrypted_vedio.mp4','rb') as file:
    encrypted_vedio = file.read()
decrypted = Fernet.decrypt(encrypted_vedio)

with open ('decrypted_vedio.mp4','wb') as file:
    file.write(decrypted)
    

#  Pdf

with open ('pdf.pdf','rb') as pdf:
    originalPdfFile = pdf.read()
encryptedpdf = Fernet.encrypt(originalPdfFile)


with open ('encrypted_pdf.pdf','wb') as file:
    file.write(encryptedpdf)

with open ('encrypted_pdf.pdf','rb') as file:
    encrypted_pdf = file.read()
decrypted = Fernet.decrypt(encrypted_pdf)

with open ('decrypted_pdf.pdf','wb') as file:
    file.write(decrypted)
    