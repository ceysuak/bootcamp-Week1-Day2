isim = input("isim: ")
soyisim = input("soyisim: ")
yaş = int(input("yaş: "))
teknoloji= input("En sevdiğin 3 teknoloji: ")
full_isim = isim + soyisim
#teknoloji ismini liste al ve sayısını yaz
tek_list = teknoloji.split(" ")
toplam_tek= len(tek_list)

print( f"isim Soyisim: {full_isim.upper()}")
print(f" isim uzunluğu: {len(full_isim)}")
print(f" sevdiğin teknolojiler: \n {tek_list}")
print(f"toplam teknoloji: {toplam_tek}")

#renkler 
kırmızı = "\033[31m"
yesil = "\033[32m"
#durum çıktısı
print( yesil +"durum:")
print( yesil + "Yazılım yolculuğuna hazırsın" if yaş >18 else "Erken başladın, bu çok iyi")
print(kırmızı+"Keşfetmeye açıksın" if toplam_tek >=3 else "Listeyi genişletebilirsin")