SQLi/XSS Log Tabanlı Girdi Fİltre ve Tarama Aracı
Projenin Amacı 
Bu proje, web formlarından alınan kullanıcı girdilerindeki olası SQL Injection ve Cross-Site Scripting saldırı kalıprlarını tespit etmek amacıyla geliştirilmiştir.
Kullanılan Teknolojiler
Python 3
Kali Linux
Visual Studio Code
Regular Expressions (Regex)
JSON
Oracle VirtualBox

Proje Dosyaları
scanner.py: Ana tarama programı.
form_submissions.txt: Örnek kullanıcı girdileri.
report.json: Tarama sonuçları ve risk raporu.
README.md: Proje açıklaması.

Programın Özellikleri
Log dosyasını satır satır okuma
SQL Injection ve XSS kalıplarını arama
ŞÜpheli girdilerin satır numaralarını belirleme
Risk seviyelerini sınıflandırma
Güvenlik önerilerini sunma
JSON formatında rapor oluşturma

Sınırlamalar
Program kural tabanlı çalışmaktadır. Yanlış pozitif ve yanlış negatif sonuçlar üretebilir. Gerçek saldırıları doğrudan engellemez; şüpheli girleri tespit ederek raporlar.
