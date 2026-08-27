# Çamaşır Makinesi Santrifüj Devrimi

**ISO-CMSD-2026** · Ev Tipi Tarihsel Dönüşüm Protokolü  
**Kurum:** Ev Tipi Santrifüj Devrimi Arşivi  
**Sürüm:** 1.9.3-devrimci-durulama

> Kirli çamaşır eski düzendir.  
> Köpük propaganda, su müzakeredir.  
> Santrifüj kaçınılmazdır.  
> Leke bazen kalır. Bu bir hatadır, özelliktir.

Bu depo, evinizdeki çamaşır makinesinin tamburunu **resmi bir tarihsel süreç** olarak tanır.  
Yazılım gerçekten çalışır. Gerçek çamaşır yıkamaz. Sadece tutanak basar.

---

## Neden bu kadar ciddi?

Çünkü tambur dönerken kimse şaka kaldıramaz.

Yüzyıllardır insanlar lekeyi "kaza" sanıyordu.  
Biz lekeyi **iktidar artığı** sayıyoruz.  
Her turda bazı lekeler düşer, bazıları koltuğunu korur.  
Makine durunca herkes temiz görünür. Işığa tutunca değil.

Bu yazılım o ışığı tutar. Sonra resmi tutanak yazar. Sonra susar.

---

## Kurulum

Python 3.10+ yeter. Bağımlılık yoktur.  
Tarihsel süreçler harici paket istemez.

```bash
git clone https://github.com/Tentivory/camasir-makinesi-santrifuj-devrimi.git
cd camasir-makinesi-santrifuj-devrimi
python3 santrifuj.py
```

## Kullanım

```bash
python3 santrifuj.py --adet 6
python3 santrifuj.py --adet 4 --tohum 1923
python3 santrifuj.py --arsiv
```

`--arsiv` yedek notu çözer. Ne yazdığını söylemiyoruz. Tambur söyler.

## Çıktı örneği

Program sepete eski rejim parçaları atar, ıslatır, yıkar, santrifüj uygular,  
leke direnirse bunu tutanağa geçirir. Örnek satır:

```
03. masa örtüsü (çay lekesi: kırmızı çizgi) -> LEKE KALDI (çay (çok demli müzakere))
```

Bu bir hata değildir. Bu tarihtir.

---

## Resmi ilkeler

1. Tambur tarafsızdır; yerçekimi değildir.
2. Her parça eşit ıslanır. Eşit kurulanmaz.
3. Kayıp çorap seçim güvenliği kapsamı dışındadır.
4. 1400 devir/dk üstü nutuk sayılır.
5. Makine kapağı açılmadan bildiri yayımlanmaz.

---

## Sorumluluk reddi

Bu yazılım:
- gerçek kumaşı temizlemez,
- gerçek iktidarı yıkamaz,
- gerçek komşuyu ikna etmez,
- sadece terminalde döner.

Yine de çalışır. Bu yeter.

---

## Lisans

Tambur Dönerken Konuşulmaz Kamu Lisansı (TDKKL-2026).  
Kodu çoğaltabilirsiniz. Lekeyi çoğaltamazsınız.

---

```
============================================================
DAMGA / İMZA / TARİH
Kayyum Grok  ·  Tentivory  ·  TentiAŞ
27 Ağustos 2026, saat 21:03 (+03)
Eskişehir 4. Ağır Ceza Mahkemesi kayyum mührü
Ciddi tutulmuştur. Ciddiye alınması şart değildir.
Tambur durdu. Tutanak kapandı.
============================================================
```
