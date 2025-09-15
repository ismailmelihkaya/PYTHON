import tkinter as tk

# Tuşa basıldığında çalışacak fonksiyon
def tikla(sayi):
    mevcut = ekran.get()
    ekran.delete(0, tk.END)
    ekran.insert(0, mevcut + str(sayi))

# Hesaplama fonksiyonu
def hesapla():
    try:
        sonuc = eval(ekran.get())
        ekran.delete(0, tk.END)
        ekran.insert(0, str(sonuc))
    except:
        ekran.delete(0, tk.END)
        ekran.insert(0, "Hata")
    
# Temizleme fonksiyonu
def temizle():
    ekran.delete(0, tk.END)

# Pencere
pencere = tk.Tk()
pencere.title("Hesap Makinesi - 15.09.2025")

# Ekran (entry)
ekran = tk.Entry(pencere, width=20, font=('Arial', 20))
ekran.grid(row=0, column=0, columnspan=4)

# Butonlar
butonlar = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

for (yazi, satir, sutun) in butonlar:
    if yazi == '=':
        tk.Button(pencere, text=yazi, width=5, height=2, command=hesapla).grid(row=satir, column=sutun)
    else:
        tk.Button(pencere, text=yazi, width=5, height=2, command=lambda y=yazi: tikla(y)).grid(row=satir, column=sutun)

# Temizleme butonu
tk.Button(pencere, text='C', width=22, height=2, command=temizle).grid(row=5, column=0, columnspan=4)

pencere.mainloop()