


işlemler= { }

def hesap_olusturma(ad, banka, bakiye=0):
   if ad in işlemler :
      print(f"(ad) kişinin kayıtlı hesabı vardır.")
   if ad not in işlemler:
    işlemler[ad]={"banka": banka, "bakiye": bakiye}
    print(f"{ad} için {banka} bankasında hesap oluşturulmuştur.Bakiyeniz{işlemler[ad]['bakiye']}")
def bakiye_sorgula(ad):
   if ad not in işlemler:
      print("{ad} kayıtlı hesap bulunamadı.")
      return
   print(f"{ad}'ın {'banka'} bankasındaki bakiyesi {işlemler[ad]['bakiye']}dir. ")
def para_yatırma(ad,miktar):
   if ad not in işlemler:
      print(f"{ad} için kayıtlı hesap bulunamadı.")
      return
   if miktar<= 0:
      print("geçerli bir tutar giriniz.")
      return
   işlemler[ad]["bakiye"] += miktar
   print(f"{ad}'ın hesabına {miktar} para yatırıldı.Güncel bakiyeniz {işlemler[ad]['bakiye']}") 
def para_çekme(ad,tutar):
    if ad not in işlemler:
        print(f"{ad} için bir hesap bulunamadı!")
        return
    if tutar <= 0:
        print("Geçerli  miktar giriniz")
        return
    if tutar > işlemler[ad]["bakiye"]:
        print(f"Bakiye yetersiz {ad}'ın mevcut bakiyesi: {işlemler[ad]['bakiye']} TL")
        return
    işlemler[ad]["bakiye"] -= tutar
    print(f"{ad} hesabından {tutar} TL çekildi. Yeni bakiye: {işlemler[ad]['bakiye']} TL")
  
  

def say_hello():
    print("Merhaba online bankacılık sistemine hoşgeldiniz.")
say_hello()

def ana_menu():
    while True:
     print(" 1. hesap oluştur.")
     print(" 2. bakiye sorgulama")
     print(" 3. para yatırma")
     print(" 4. para çekme")
     print(" 5. çıkış")
     choice = input(" Yapmak istediğiniz işlemi seçiniz. (1-6):")

     if choice == "1":
        ad = input("Müşteri Adı:")
        banka = input("Banka Adı:")
        bakiye = float(input("Başlangıç bakiyeniz: 0 TL.Bakiye girebilirsiniz")) 
        hesap_olusturma(ad,banka,bakiye) 
     elif choice == "2":
        ad = input("Müşteri Adı:")
        bakiye_sorgula(ad)
     elif choice == "3":
        ad = input("Müşteri Adı:")
        miktar = float(input("Yatıralacak miktarı giriniz:"))
        para_yatırma(ad,miktar)
     elif choice == "4":
        ad = input("Müşteri Adı:")
        tutar = float(input("Çekilecek tutarı giriniz."))
        para_çekme(ad, tutar) 
     elif choice== "5":
        print("Çıkış yapılıyor.")
        break
     else :
        print("Geçersiz seçim. Lütfen 1-6 arasında seçim yapınız.")




ana_menu()
