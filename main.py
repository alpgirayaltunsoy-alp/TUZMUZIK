import asyncio
import pygame
import random
import math

pygame.init()

# ==========================================
# EKRAN
# ==========================================

W, H = 1100, 720

screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("TuzMüzik - Tuzluk + Müzik")

clock = pygame.time.Clock()

# ==========================================
# RENKLER
# ==========================================

BG = (12, 14, 32)
PANEL = (27, 31, 59)
PANEL2 = (39, 44, 77)

WHITE = (245, 245, 255)
MUTED = (155, 165, 195)

PURPLE = (150, 90, 255)
PINK = (255, 90, 180)
CYAN = (65, 215, 235)
GREEN = (70, 220, 145)
YELLOW = (255, 210, 100)
RED = (255, 90, 100)

# ==========================================
# FONTLAR
# ==========================================

font = pygame.font.Font(None, 28)
small = pygame.font.Font(None, 22)
medium = pygame.font.Font(None, 38)
medium.set_bold(True)
big = pygame.font.Font(None, 56)
big.set_bold(True)

# ==========================================
# OYUN DEĞİŞKENLERİ
# ==========================================

score = 0
candies = 0

state = "color"
previous_state = "color"

selected_color = None
selected_number = None

animation = 0
fold_progress = 0

answered = False
message = ""

current_question = None
used_questions = []

market_message = ""

# ==========================================
# RENKLER
# ==========================================

COLORS = {
    "PEMBE": PINK,
    "MOR": PURPLE,
    "TURKUAZ": CYAN,
    "SARI": YELLOW
}

# ==========================================
# SORULAR
# ==========================================

questions = [

    ('İkilik nota kaç vuruştur?',
     ['1', '2', '4', '8'], 1),
    ('Dörtlük nota kaç vuruştur?',
     ['1', '2', '3', '4'], 0),
    ('Sekizlik nota, dörtlük notanın neyidir?',
     ['İki katı', 'Yarısı', 'Dört katı', 'Aynısı'], 1),
    ('Kaç temel nota ismi vardır?',
     ['5', '6', '7', '8'], 2),
    ('Diyez işareti ne yapar?',
     ['Yarım ses yükseltir', 'Yarım ses düşürür', 'Sesi susturur', 'Sesi uzatır'], 0),
    ('Bemol işareti ne yapar?',
     ['Sesi yükseltir', 'Yarım ses düşürür', 'Sesi uzatır', 'Sesi keser'], 1),
    ('En uzun nota hangisidir?',
     ['Sekizlik', 'Dörtlük', 'İkilik', 'Birlik'], 3),
    ('Sol anahtarı hangi notayı gösterir?',
     ['Do', 'Sol', 'Fa', 'La'], 1),
    ('Forte ne demektir?',
     ['Yavaş', 'Sessiz', 'Güçlü', 'Hızlı'], 2),
    ('Piyano hangi çalgı grubundadır?',
     ['Yaylı', 'Üflemeli', 'Tuşlu', 'Vurmalı'], 2),
    ('Melodi nedir?',
     ['Ritim', 'Ezgi', 'Sessizlik', 'Gürültü'], 1),
    ('Birlik nota kaç dörtlük vuruştur?',
     ['1', '2', '3', '4'], 3),
    ('Allegro ne demektir?',
     ['Yavaş', 'Hızlı ve canlı', 'Sessiz', 'Ağır'], 1),
    ('Fa anahtarı hangi notayı gösterir?',
     ['Do', 'Mi', 'Fa', 'Sol'], 2),
    ('Onaltılık nota, dörtlüğün kaçta kaçıdır?',
     ['Yarısı', 'Dörtte biri', 'İki katı', 'Aynısı'], 1),
    ("4/4'lük ölçü kaç dörtlük vuruştur?",
     ['2', '3', '4', '8'], 2),
    ('Sekizlik nota kaç bayrak taşır?',
     ['1', '2', '3', '4'], 0),
    ('Müzikte sessizlik işaretine ne denir?',
     ['Diyez', 'Es', 'Ölçü', 'Nota'], 1),
    ('Adagio ne demektir?',
     ['Hızlı', 'Yavaş', 'Güçlü', 'Sessiz'], 1),
    ('Ritim neyi ifade eder?',
     ['Zaman düzenini', 'Nota rengini', 'Ses yüksekliğini', 'Enstrüman türünü'], 0),
    ('Müzikte crescendo ne demektir?',
     ['Giderek yükselmek', 'Giderek yavaşlamak', 'Sesi kesmek', 'Sessiz çalmak'], 0),
    ('Üçleme kaç eşit parçadan oluşur?',
     ['2', '3', '4', '8'], 1),
    ('Soprano hangi ses türüdür?',
     ['En ince kadın sesi', 'En kalın erkek sesi', 'Orta erkek sesi', 'En kalın kadın sesi'], 0),
    ('Majör dizi genellikle nasıl bir duyum verir?',
     ['Neşeli/parlak', 'Her zaman hüzünlü', 'Sessiz', 'Ritimsiz'], 0),
    ('Müzikte ölçü çizgisi ne işe yarar?',
     ['Ölçüleri ayırır', 'Sesi yükseltir', 'Notayı uzatır', 'Tempoyu düşürür'], 0),
    ('Dizekte (portede) kaç çizgi vardır?',
     ['5', '4', '6', '7'], 0),
    ('Dizekte çizgiler arasında kaç aralık vardır?',
     ['3', '4', '5', '6'], 1),
    ('Natürel işareti ne yapar?',
     ['Değiştirici işareti iptal eder', 'Tempoyu artırır', 'Sesi susturur', 'Sesi iki kat uzatır'], 0),
    ('Nota yanındaki tek nokta süreyi ne kadar uzatır?',
     ['Çeyreği kadar', 'Üç katı kadar', 'Yarısı kadar', 'İki katı kadar'], 2),
    ('Noktalı ikilik nota kaç dörtlük vuruştur?',
     ['2', '5', '3', '4'], 2),
    ('Noktalı dörtlük nota kaç dörtlük vuruştur?',
     ['2,5', '1', '2', '1,5'], 3),
    ('Noktalı birlik nota kaç dörtlük vuruştur?',
     ['4', '6', '5', '8'], 1),
    ('Aynı sesteki iki notayı birleştirip süreyi uzatan nedir?',
     ['Ölçü çizgisi', 'Es', 'Diyez', 'Uzatma bağı'], 3),
    ('Puandorg (fermata) ne anlatır?',
     ['Sesin kesik çalınmasını', 'Parçanın hızlanmasını', 'Sesin incelmesini', 'Sesin normalden uzun tutulmasını'], 3),
    ("3/4'lük ölçüde kaç dörtlük vuruş vardır?",
     ['6', '3', '4', '2'], 1),
    ("2/4'lük ölçüde kaç dörtlük vuruş vardır?",
     ['2', '4', '3', '8'], 0),
    ("6/8'lik ölçüde kaç sekizlik vardır?",
     ['8', '6', '4', '3'], 1),
    ('Vals genellikle hangi ölçüyle yazılır?',
     ['5/8', '3/4', '2/4', '4/4'], 1),
    ('Ölçü rakamında üstteki sayı neyi gösterir?',
     ['Çalgı sayısını', 'Sesin gücünü', 'Parçanın hızını', 'Ölçüdeki vuruş sayısını'], 3),
    ('C harfi ölçü işareti olarak neyi gösterir?',
     ['2/4', '4/4', '3/4', '6/8'], 1),
    ('Parçanın sonunu hangi işaret gösterir?',
     ['Nefes işareti', 'Bitiş çizgisi', 'Sol anahtarı', 'Bağ'], 1),
    ('İki nokta ve çift çizgi çoğunlukla neyi gösterir?',
     ['Susmayı', 'Ton değişimini', 'Tekrarı', 'Hızlanmayı'], 2),
    ('Aksak ritme örnek hangi ölçüdür?',
     ['3/4', '4/4', '2/4', '9/8'], 3),
    ('Metronom neyi belirlemeye yarar?',
     ['Akordun türünü', 'Tempoyu', 'Ses rengini', 'Nota adını'], 1),
    ('BPM neyi ifade eder?',
     ['Ölçüdeki nota sayısını', 'Şarkı süresini', 'Ses şiddetini', 'Dakikadaki vuruş sayısını'], 3),
    ('Piano (p) nüans terimi ne demektir?',
     ['Kesik', 'Hızlı', 'Hafif sesle', 'Güçlü sesle'], 2),
    ('Fortissimo ne demektir?',
     ['Çok güçlü', 'Orta güçte', 'Çok hafif', 'Çok yavaş'], 0),
    ('Pianissimo ne demektir?',
     ['Çok güçlü', 'Çok hızlı', 'Çok hafif', 'Orta hafif'], 2),
    ('Mezzo forte ne demektir?',
     ['Giderek güçlü', 'Orta güçlü', 'Çok güçlü', 'Çok hafif'], 1),
    ('Mezzo piano ne demektir?',
     ['Çok güçlü', 'Orta hafif', 'Orta güçlü', 'Çok hafif'], 1),
    ('Decrescendo ne demektir?',
     ['Sesi giderek artırmak', 'Giderek hızlanmak', 'Sesi giderek azaltmak', 'Aniden durmak'], 2),
    ('Largo nasıl bir tempodur?',
     ['Hızlı ve canlı', 'Çok yavaş ve geniş', 'Orta hızda', 'Çok hızlı'], 1),
    ('Andante nasıl bir tempodur?',
     ['Son derece ağır', 'Çok hızlı', 'Aşırı canlı', 'Yürüme hızında'], 3),
    ('Moderato ne demektir?',
     ['Çok yavaş', 'Çok hızlı', 'Orta hızda', 'Giderek yavaş'], 2),
    ('Presto ne demektir?',
     ['Çok yavaş', 'Çok hızlı', 'Orta hızda', 'Hafif sesle'], 1),
    ('Accelerando ne demektir?',
     ['Giderek hızlanmak', 'Sesi azaltmak', 'Baştan almak', 'Giderek yavaşlamak'], 0),
    ('Ritardando ne demektir?',
     ['Kesik çalmak', 'Sesi artırmak', 'Giderek hızlanmak', 'Giderek yavaşlamak'], 3),
    ('A tempo ne demektir?',
     ['Parçayı bitirmek', 'Sesi kısmak', 'Önceki tempoya dönmek', 'Daha hızlı çalmak'], 2),
    ('Legato nasıl çalmaktır?',
     ['Kesik', 'Çok hızlı', 'Bağlı', 'Çok güçlü'], 2),
    ('Staccato nasıl çalmaktır?',
     ['Giderek güçlü', 'Kesik kesik', 'Ağır', 'Bağlı'], 1),
    ('Da capo (D.C.) ne demektir?',
     ['Sona atla', 'Sessiz çal', 'Yavaşla', 'Baştan tekrar et'], 3),
    ('Fine kelimesi neyi gösterir?',
     ['Hızlanmayı', 'Bitiş yerini', 'Başlangıcı', 'Tekrar sayısını'], 1),
    ('Dolce nasıl çalmayı anlatır?',
     ['Tatlı ve yumuşak', 'Kesik', 'Sert', 'Çok hızlı'], 0),
    ('Pizzicato yaylılarda ne demektir?',
     ['Yayı hızlı sürmek', 'Teli susturmak', 'Gövdeye vurmak', 'Teli parmakla çekmek'], 3),
    ('Solo ne demektir?',
     ['Orkestra icrası', 'Tek kişilik icra', 'Koro icrası', 'İki kişilik icra'], 1),
    ('İki kişilik müzik topluluğuna ne denir?',
     ['Kentet', 'Trio', 'Kuartet', 'Düet'], 3),
    ('Üç kişilik müzik topluluğuna ne denir?',
     ['Trio', 'Düet', 'Sekstet', 'Kuartet'], 0),
    ('Dört kişilik müzik topluluğuna ne denir?',
     ['Kuartet', 'Düet', 'Kentet', 'Trio'], 0),
    ('Beş kişilik müzik topluluğuna ne denir?',
     ['Sekstet', 'Kentet', 'Trio', 'Kuartet'], 1),
    ('Altı kişilik müzik topluluğuna ne denir?',
     ['Kentet', 'Sekstet', 'Oktet', 'Septet'], 1),
    ('Sekiz kişilik müzik topluluğuna ne denir?',
     ['Kuartet', 'Oktet', 'Sekstet', 'Septet'], 1),
    ('Orkestrayı yöneten kişiye ne denir?',
     ['Akortçu', 'Orkestra şefi', 'Besteci', 'Solist'], 1),
    ('Müzik eseri yaratan kişiye ne denir?',
     ['Akortçu', 'Besteci', 'Dinleyici', 'Şef'], 1),
    ('Eşliksiz koro müziğine ne denir?',
     ['Opera', 'Konçerto', 'A cappella', 'Senfoni'], 2),
    ('Solo çalgı ve orkestra için yazılan tür hangisidir?',
     ['Etüt', 'Sonat', 'Ninni', 'Konçerto'], 3),
    ('Sözleri ve sahnesiyle müzikli tiyatro türü hangisidir?',
     ['Opera', 'Senfoni', 'Sonat', 'Etüt'], 0),
    ('Teknik geliştirmek için yazılan parçaya ne denir?',
     ['Etüt', 'Marş', 'Opera', 'Ninni'], 0),
    ('Standart yaylı dörtlüsünde kaç keman vardır?',
     ['1', '2', '4', '3'], 1),
    ('Kemanda kaç tel vardır?',
     ['5', '6', '3', '4'], 3),
    ('Viyolonselde genellikle kaç tel vardır?',
     ['5', '4', '6', '7'], 1),
    ('Klasik gitarda kaç tel vardır?',
     ['4', '7', '6', '5'], 2),
    ('Standart bas gitarda kaç tel vardır?',
     ['7', '6', '8', '4'], 3),
    ('Standart akustik piyanoda kaç tuş vardır?',
     ['76', '88', '61', '100'], 1),
    ('Keman hangi çalgı grubundadır?',
     ['Üflemeli', 'Tuşlu', 'Vurmalı', 'Yaylı'], 3),
    ('Flüt hangi çalgı grubundadır?',
     ['Vurmalı', 'Üflemeli', 'Yaylı', 'Tuşlu'], 1),
    ('Davul hangi çalgı grubundadır?',
     ['Üflemeli', 'Tuşlu', 'Yaylı', 'Vurmalı'], 3),
    ('Aşağıdakilerden hangisi yaylı çalgıdır?',
     ['Trompet', 'Viyola', 'Klarnet', 'Timpani'], 1),
    ('Aşağıdakilerden hangisi tahta üflemelidir?',
     ['Tuba', 'Trompet', 'Trombon', 'Obua'], 3),
    ('Aşağıdakilerden hangisi bakır üflemelidir?',
     ['Trompet', 'Klarnet', 'Fagot', 'Obua'], 0),
    ('Aşağıdakilerden hangisi vurmalı çalgıdır?',
     ['Fagot', 'Viyola', 'Korno', 'Timpani'], 3),
    ('Aşağıdakilerden hangisi tuşlu çalgıdır?',
     ['Obua', 'Arp', 'Org', 'Tuba'], 2),
    ('Hangi çalgıda sürgü kullanılır?',
     ['Flüt', 'Piyano', 'Trombon', 'Keman'], 2),
    ('Yaylı ailesinin en kalın sesli üyesi hangisidir?',
     ['Viyolonsel', 'Viyola', 'Keman', 'Kontrbas'], 3),
    ('Yaylı ailesinin en ince sesli üyesi hangisidir?',
     ['Viyola', 'Kontrbas', 'Viyolonsel', 'Keman'], 3),
    ('Bakır üflemelilerde en kalın seslilerden hangisidir?',
     ['Flüt', 'Tuba', 'Trompet', 'Korno'], 1),
    ('Pedalları olan telli çalgı hangisidir?',
     ['Ud', 'Keman', 'Arp', 'Bağlama'], 2),
    ('Ksilofonun tuşları geleneksel olarak neden yapılır?',
     ['Deri', 'Kumaş', 'Cam', 'Ahşap'], 3),
    ('Bağlama hangi çalgı grubundadır?',
     ['Vurmalı', 'Telli', 'Üflemeli', 'Tuşlu'], 1),
    ('Ney hangi çalgı grubundadır?',
     ['Telli', 'Vurmalı', 'Tuşlu', 'Üflemeli'], 3),
    ('Kanun hangi çalgı grubundadır?',
     ['Tuşlu', 'Vurmalı', 'Üflemeli', 'Telli'], 3),
    ('Darbuka hangi çalgı grubundadır?',
     ['Vurmalı', 'Tuşlu', 'Telli', 'Üflemeli'], 0),
    ('Karadeniz ile en çok özdeşleşen yaylı çalgı hangisidir?',
     ['Ney', 'Kemençe', 'Kanun', 'Ud'], 1),
    ('Perdesiz, armut gövdeli telli çalgı hangisidir?',
     ['Gitar', 'Tambur', 'Bağlama', 'Ud'], 3),
    ('Davula en sık eşlik eden halk çalgısı hangisidir?',
     ['Arp', 'Obua', 'Zurna', 'Piyano'], 2),
    ('Parmaklara takılan yüzüklü mızraplarla çalınan hangisidir?',
     ['Kudüm', 'Zurna', 'Ney', 'Kanun'], 3),
    ('Ney geleneksel olarak neden yapılır?',
     ['Deri', 'Bakır', 'Kamış', 'Cam'], 2),
    ("İstiklal Marşı'nın bestecisi kimdir?",
     ['Ulvi Cemal Erkin', 'Adnan Saygun', 'Osman Zeki Üngör', 'Cemal Reşit Rey'], 2),
    ("İstiklal Marşı'nın sözleri kime aittir?",
     ['Mehmet Akif Ersoy', 'Ziya Gökalp', 'Yahya Kemal', 'Namık Kemal'], 0),
    ("Onuncu Yıl Marşı'nın bestecisi kimdir?",
     ['Itri', 'Osman Zeki Üngör', 'Cemal Reşit Rey', 'Fazıl Say'], 2),
    ("Yunus Emre Oratoryosu'nun bestecisi kimdir?",
     ['Ahmed Adnan Saygun', 'Fazıl Say', 'Dede Efendi', 'Aşık Veysel'], 0),
    ("Türk Beşleri'nden biri hangisidir?",
     ['Ulvi Cemal Erkin', 'Tanburi Cemil Bey', 'Itri', 'Dede Efendi'], 0),
    ('"Kara Toprak" eseriyle tanınan halk ozanı kimdir?',
     ['Itri', 'Münir Nurettin', 'Aşık Veysel', 'Fazıl Say'], 2),
    ('Piyanist ve besteci olan sanatçı hangisidir?',
     ['Fazıl Say', 'Itri', 'Neşet Ertaş', 'Aşık Veysel'], 0),
    ('"Bozkırın Tezenesi" diye anılan sanatçı kimdir?',
     ['Cem Karaca', 'Barış Manço', 'Neşet Ertaş', 'Aşık Veysel'], 2),
    ('Türk halk müziğinde ölçülü, ritmik ezgilere ne denir?',
     ['Taksim', 'Kırık hava', 'Uzun hava', 'Gazel'], 1),
    ('Serbest ritimli halk ezgisine ne denir?',
     ['Marş', 'Vals', 'Kırık hava', 'Uzun hava'], 3),
    ('Türk müziğinde doğaçlama çalgı icrasına ne denir?',
     ['Peşrev', 'Nakarat', 'Beste', 'Taksim'], 3),
    ('Zeybek en çok hangi bölgeyle anılır?',
     ['Güneydoğu Anadolu', 'Karadeniz', 'Ege', 'Doğu Anadolu'], 2),
    ('Horon en çok hangi bölgeyle anılır?',
     ['Karadeniz', 'Ege', 'Akdeniz', 'İç Anadolu'], 0),
    ('Für Elise kimin eseridir?',
     ['Beethoven', 'Mozart', 'Chopin', 'Bach'], 0),
    ('Dört Mevsim kimin eseridir?',
     ['Bach', 'Brahms', 'Vivaldi', 'Haydn'], 2),
    ('Sihirli Flüt operası kimindir?',
     ['Verdi', 'Mozart', 'Rossini', 'Wagner'], 1),
    ('Kuğu Gölü balesinin bestecisi kimdir?',
     ['Çaykovski', 'Stravinski', 'Liszt', 'Chopin'], 0),
    ('Fındıkkıran balesinin bestecisi kimdir?',
     ['Prokofyev', 'Çaykovski', 'Debussy', 'Ravel'], 1),
    ('Neşeye Övgü hangi bestecinin 9. Senfonisindedir?',
     ['Beethoven', 'Haydn', 'Schubert', 'Mozart'], 0),
    ('Türk Marşı (Rondo alla Turca) kimin eseridir?',
     ['Chopin', 'Verdi', 'Mozart', 'Vivaldi'], 2),
    ('Bolero adlı orkestra eseri kimindir?',
     ['Handel', 'Bach', 'Ravel', 'Bizet'], 2),
    ('Carmen operasının bestecisi kimdir?',
     ['Puccini', 'Mozart', 'Verdi', 'Bizet'], 3),
    ('Aida operasının bestecisi kimdir?',
     ['Bizet', 'Rossini', 'Verdi', 'Wagner'], 2),
    ('Sevil Berberi operasının bestecisi kimdir?',
     ['Rossini', 'Puccini', 'Bizet', 'Verdi'], 0),
    ('Messiah oratoryosunun bestecisi kimdir?',
     ['Mozart', 'Handel', 'Bach', 'Haydn'], 1),
    ('Brandenburg Konçertoları kimindir?',
     ['Vivaldi', 'Bach', 'Handel', 'Beethoven'], 1),
    ('Piyano eserleriyle tanınan Polonyalı besteci kimdir?',
     ['Verdi', 'Grieg', 'Chopin', 'Vivaldi'], 2),
    ('Peer Gynt müziğinin bestecisi kimdir?',
     ['Chopin', 'Grieg', 'Ravel', 'Brahms'], 1),
    ('Mavi Tuna valsi kimindir?',
     ['Brahms', 'II. Johann Strauss', 'Schubert', 'Liszt'], 1),
    ('Peter ve Kurt eserinin bestecisi kimdir?',
     ['Debussy', 'Stravinski', 'Çaykovski', 'Prokofyev'], 3),
    ('Hayvanlar Karnavalı kimin eseridir?',
     ['Saint-Saëns', 'Debussy', 'Bizet', 'Ravel'], 0),
    ('En kalın erkek ses türü hangisidir?',
     ['Alto', 'Bas', 'Bariton', 'Tenor'], 1),
    ('En ince erkek ses türü hangisidir (verilenlerde)?',
     ['Tenor', 'Bas', 'Bariton', 'Bas-bariton'], 0),
    ('Tenor ile bas arasındaki erkek sesi hangisidir?',
     ['Alto', 'Bariton', 'Soprano', 'Mezzosoprano'], 1),
    ('En kalın kadın ses türü hangisidir (verilenlerde)?',
     ['Soprano', 'Koloratur soprano', 'Mezzosoprano', 'Alto'], 3),
    ('Sesin inceliğini ve kalınlığını belirleyen nedir?',
     ['Genlik', 'Tempo', 'Frekans', 'Süre'], 2),
    ('Frekansın birimi nedir?',
     ['Saniye', 'Metre', 'Desibel', 'Hertz'], 3),
    ('Ses şiddeti düzeyi hangi birimle ifade edilir?',
     ['Hertz', 'Desibel', 'Litre', 'Volt'], 1),
    ('Aynı notayı çalan iki çalgıyı ayırt ettiren nedir?',
     ['Ölçü', 'Tını', 'Anahtar', 'Tempo'], 1),
    ('Ses aşağıdakilerden hangisinde yayılamaz?',
     ['Demir', 'Su', 'Hava', 'Boşluk'], 3),
    ("Standart akortta La sesi çoğunlukla kaç Hz'dir?",
     ['440', '330', '220', '500'], 0),
    ('Aynı anda duyulan en az üç farklı sesli yapıya ne denir?',
     ['Es', 'Ölçü', 'Tempo', 'Akor'], 3),
    ('Seslerin art arda anlamlı dizilmesine ne denir?',
     ['Akor', 'Nüans', 'Melodi', 'Tını'], 2),
    ('Müzikte hız kavramına ne denir?',
     ['Nüans', 'Tempo', 'Armoni', 'Tını'], 1),
    ('Ses gücündeki değişimleri anlatan kavram hangisidir?',
     ['Ölçü', 'Tempo', 'Nüans', 'Anahtar'], 2),
    ('Bir oktav kaç yarım sese bölünür (Batı müziğinde)?',
     ['7', '12', '8', '10'], 1),
    ('Majör dizide yarım sesler hangi dereceler arasındadır?',
     ['3-4 ve 7-8', '1-2 ve 4-5', '4-5 ve 6-7', '2-3 ve 5-6'], 0),
    ('Doğal minör dizide yarım sesler nerededir?',
     ['2-3 ve 5-6', '4-5 ve 6-7', '1-2 ve 4-5', '3-4 ve 7-8'], 0),
    ('Pentatonik dizide oktav içinde kaç farklı ses vardır?',
     ['5', '6', '8', '7'], 0),
    ('Kromatik dizide oktav içinde kaç farklı ses vardır?',
     ['8', '12', '5', '7'], 1),
    ('Sol anahtarında alttan ikinci çizgideki nota hangisidir?',
     ['Sol', 'Mi', 'La', 'Si'], 0),
    ('Fa anahtarında üstten ikinci çizgideki nota hangisidir?',
     ['La', 'Fa', 'Do', 'Re'], 1),
    ('Sol anahtarında en alt çizgideki nota hangisidir?',
     ['Sol', 'Do', 'Fa', 'Mi'], 3),
    ('Sol anahtarında orta çizgideki nota hangisidir?',
     ['La', 'Sol', 'Do', 'Si'], 3),
    ('Sol anahtarında en üst çizgideki nota hangisidir?',
     ['Mi', 'Fa', 'Sol', 'Re'], 1),
    ('Sol anahtarında ilk aralıktaki nota hangisidir?',
     ['Mi', 'Sol', 'Fa', 'La'], 2),
    ('Si diyez, eşit tamperamanda hangi sesle aynıdır?',
     ['La', 'Re', 'Si bemol', 'Do'], 3),
    ('Do diyez ile aynı sesi veren (anarmonik) hangisidir?',
     ['Re bemol', 'Re diyez', 'Do bemol', 'Si diyez'], 0),
    ('Fa diyez ile anarmonik olan hangisidir?',
     ['Sol bemol', 'Mi diyez', 'Sol diyez', 'Fa bemol'], 0),
    ('La diyez ile anarmonik olan hangisidir?',
     ['Si bemol', 'Sol diyez', 'Si diyez', 'La bemol'], 0),
    ('Do notasının harf karşılığı hangisidir?',
     ['C', 'F', 'E', 'G'], 0),
    ('Harf sisteminde C hangi notadır?',
     ['Re', 'Si', 'La', 'Do'], 3),
    ('Re notasının harf karşılığı hangisidir?',
     ['C', 'F', 'A', 'D'], 3),
    ('Harf sisteminde D hangi notadır?',
     ['La', 'Do', 'Mi', 'Re'], 3),
    ('Mi notasının harf karşılığı hangisidir?',
     ['G', 'B', 'E', 'C'], 2),
    ('Harf sisteminde E hangi notadır?',
     ['Mi', 'Re', 'Sol', 'Do'], 0),
    ('Fa notasının harf karşılığı hangisidir?',
     ['F', 'G', 'A', 'C'], 0),
    ('Harf sisteminde F hangi notadır?',
     ['La', 'Si', 'Do', 'Fa'], 3),
    ('Sol notasının harf karşılığı hangisidir?',
     ['D', 'G', 'C', 'A'], 1),
    ('Harf sisteminde G hangi notadır?',
     ['Si', 'La', 'Sol', 'Fa'], 2),
    ('La notasının harf karşılığı hangisidir?',
     ['C', 'A', 'D', 'B'], 1),
    ('Harf sisteminde A hangi notadır?',
     ['Mi', 'La', 'Re', 'Sol'], 1),
    ('Si notasının harf karşılığı hangisidir?',
     ['C', 'B', 'D', 'F'], 1),
    ('Harf sisteminde B hangi notadır?',
     ['Si', 'Re', 'Mi', 'Sol'], 0),
    ('Çıkıcı nota sırasında Do notasından hemen sonra ne gelir?',
     ['Re', 'La', 'Mi', 'Do'], 0),
    ('Çıkıcı nota sırasında Do notasından hemen önce ne gelir?',
     ['Sol', 'Do', 'Si', 'Mi'], 2),
    ('Çıkıcı nota sırasında Re notasından hemen sonra ne gelir?',
     ['La', 'Do', 'Re', 'Mi'], 3),
    ('Çıkıcı nota sırasında Re notasından hemen önce ne gelir?',
     ['Si', 'Do', 'La', 'Sol'], 1),
    ('Çıkıcı nota sırasında Mi notasından hemen sonra ne gelir?',
     ['La', 'Fa', 'Mi', 'Sol'], 1),
    ('Çıkıcı nota sırasında Mi notasından hemen önce ne gelir?',
     ['Si', 'Re', 'Fa', 'Mi'], 1),
    ('Çıkıcı nota sırasında Fa notasından hemen sonra ne gelir?',
     ['Si', 'Sol', 'Do', 'Re'], 1),
    ('Çıkıcı nota sırasında Fa notasından hemen önce ne gelir?',
     ['Fa', 'La', 'Sol', 'Mi'], 3),
    ('Çıkıcı nota sırasında Sol notasından hemen sonra ne gelir?',
     ['Si', 'Mi', 'La', 'Fa'], 2),
    ('Çıkıcı nota sırasında Sol notasından hemen önce ne gelir?',
     ['Do', 'Si', 'Fa', 'La'], 2),
    ('Çıkıcı nota sırasında La notasından hemen sonra ne gelir?',
     ['Sol', 'Fa', 'Re', 'Si'], 3),
    ('Çıkıcı nota sırasında La notasından hemen önce ne gelir?',
     ['Mi', 'Re', 'Sol', 'Fa'], 2),
    ('Çıkıcı nota sırasında Si notasından hemen sonra ne gelir?',
     ['La', 'Re', 'Do', 'Sol'], 2),
    ('Çıkıcı nota sırasında Si notasından hemen önce ne gelir?',
     ['Si', 'Mi', 'La', 'Sol'], 2),
    ('1 birlik notanın süresine kaç i̇kilik nota sığar?',
     ['16', '8', '32', '2'], 3),
    ('1 birlik notanın süresine kaç dörtlük nota sığar?',
     ['4', '8', '16', '32'], 0),
    ('1 birlik notanın süresine kaç sekizlik nota sığar?',
     ['32', '2', '4', '8'], 3),
    ('1 birlik notanın süresine kaç onaltılık nota sığar?',
     ['16', '8', '32', '2'], 0),
    ('1 i̇kilik notanın süresine kaç dörtlük nota sığar?',
     ['8', '2', '4', '16'], 1),
    ('1 i̇kilik notanın süresine kaç sekizlik nota sığar?',
     ['32', '16', '4', '8'], 2),
    ('1 i̇kilik notanın süresine kaç onaltılık nota sığar?',
     ['2', '4', '8', '16'], 2),
    ('1 dörtlük notanın süresine kaç sekizlik nota sığar?',
     ['2', '4', '16', '32'], 0),
    ('1 dörtlük notanın süresine kaç onaltılık nota sığar?',
     ['32', '2', '4', '16'], 2),
    ('1 sekizlik notanın süresine kaç onaltılık nota sığar?',
     ['16', '32', '4', '2'], 3),
    ('3 tane ikilik nota toplam kaç dörtlük vuruştur?',
     ['5', '7', '6', '8'], 2),
    ('5 tane ikilik nota toplam kaç dörtlük vuruştur?',
     ['10', '9', '12', '11'], 0),
    ('6 tane ikilik nota toplam kaç dörtlük vuruştur?',
     ['11', '12', '13', '14'], 1),
    ('7 tane ikilik nota toplam kaç dörtlük vuruştur?',
     ['16', '14', '13', '15'], 1),
    ('3 tane birlik nota toplam kaç dörtlük vuruştur?',
     ['12', '13', '11', '14'], 0),
    ('5 tane birlik nota toplam kaç dörtlük vuruştur?',
     ['22', '21', '20', '19'], 2),
    ('6 tane birlik nota toplam kaç dörtlük vuruştur?',
     ['23', '24', '26', '25'], 1),
    ('7 tane birlik nota toplam kaç dörtlük vuruştur?',
     ['27', '30', '29', '28'], 3),
    ('3 tane dörtlük nota toplam kaç dörtlük vuruştur?',
     ['4', '5', '3', '2'], 2),
    ('5 tane dörtlük nota toplam kaç dörtlük vuruştur?',
     ['6', '5', '4', '7'], 1),
    ('6 tane dörtlük nota toplam kaç dörtlük vuruştur?',
     ['6', '8', '5', '7'], 0),
    ('7 tane dörtlük nota toplam kaç dörtlük vuruştur?',
     ['6', '8', '7', '9'], 2),
    ('Küçük ikili aralığı kaç yarım sestir?',
     ['9', '1', '12', '8'], 1),
    ('Büyük ikili aralığı kaç yarım sestir?',
     ['2', '3', '4', '9'], 0),
    ('Küçük üçlü aralığı kaç yarım sestir?',
     ['6', '3', '10', '8'], 1),
    ('Büyük üçlü aralığı kaç yarım sestir?',
     ['3', '4', '8', '10'], 1),
    ('Tam dörtlü aralığı kaç yarım sestir?',
     ['6', '7', '8', '5'], 3),
    ('Artık dörtlü aralığı kaç yarım sestir?',
     ['6', '8', '4', '12'], 0),
    ('Tam beşli aralığı kaç yarım sestir?',
     ['3', '7', '2', '12'], 1),
    ('Küçük altılı aralığı kaç yarım sestir?',
     ['8', '11', '4', '3'], 0),
    ('Büyük altılı aralığı kaç yarım sestir?',
     ['8', '1', '3', '9'], 3),
    ('Küçük yedili aralığı kaç yarım sestir?',
     ['10', '1', '5', '12'], 0),
    ('Büyük yedili aralığı kaç yarım sestir?',
     ['3', '11', '7', '9'], 1),
    ('Tam sekizli aralığı kaç yarım sestir?',
     ['6', '12', '10', '11'], 1),
    ('Do majör dizisinin 3. sesi hangisidir?',
     ['Sol diyez', 'Do', 'Fa', 'Mi'], 3),
    ('Do majör dizisinin 4. sesi hangisidir?',
     ['Sol diyez', 'Fa', 'Do diyez', 'Fa diyez'], 1),
    ('Do majör dizisinin 5. sesi hangisidir?',
     ['Fa diyez', 'Sol', 'Si bemol', 'Sol diyez'], 1),
    ('Do majör dizisinin 7. sesi hangisidir?',
     ['Si', 'Do diyez', 'Re', 'Fa diyez'], 0),
    ('Sol majör dizisinin 3. sesi hangisidir?',
     ['Si', 'Do', 'Re', 'Fa'], 0),
    ('Sol majör dizisinin 4. sesi hangisidir?',
     ['Do', 'Fa', 'Sol', 'Do diyez'], 0),
    ('Sol majör dizisinin 5. sesi hangisidir?',
     ['Re', 'Mi', 'Si', 'Do'], 0),
    ('Sol majör dizisinin 7. sesi hangisidir?',
     ['Fa diyez', 'Re', 'Mi', 'Do'], 0),
    ('Re majör dizisinin 3. sesi hangisidir?',
     ['Sol diyez', 'Re', 'La', 'Fa diyez'], 3),
    ('Re majör dizisinin 4. sesi hangisidir?',
     ['Si bemol', 'Re', 'Do', 'Sol'], 3),
    ('Re majör dizisinin 5. sesi hangisidir?',
     ['La', 'Fa', 'Fa diyez', 'Mi'], 0),
    ('Re majör dizisinin 7. sesi hangisidir?',
     ['Sol diyez', 'La', 'Sol', 'Do diyez'], 3),
    ('Fa majör dizisinin 3. sesi hangisidir?',
     ['Sol diyez', 'Do diyez', 'Re', 'La'], 3),
    ('Fa majör dizisinin 4. sesi hangisidir?',
     ['Sol diyez', 'Fa diyez', 'Do diyez', 'Si bemol'], 3),
    ('Fa majör dizisinin 5. sesi hangisidir?',
     ['La', 'Do', 'Do diyez', 'Mi'], 1),
    ('Fa majör dizisinin 7. sesi hangisidir?',
     ['Fa', 'Si', 'Re', 'Mi'], 3),
    ('La majör dizisinin 3. sesi hangisidir?',
     ['Sol', 'Fa diyez', 'Do diyez', 'Mi'], 2),
    ('La majör dizisinin 4. sesi hangisidir?',
     ['Do', 'Sol diyez', 'Sol', 'Re'], 3),
    ('La majör dizisinin 5. sesi hangisidir?',
     ['Sol diyez', 'Si', 'Mi', 'Fa'], 2),
    ('La majör dizisinin 7. sesi hangisidir?',
     ['Do', 'Sol', 'Do diyez', 'Sol diyez'], 3),
    ('Do majörün ilgili minörü hangisidir?',
     ['Re minör', 'Mi minör', 'Do diyez minör', 'La minör'], 3),
    ('Sol majörün ilgili minörü hangisidir?',
     ['Mi minör', 'Si minör', 'Re minör', 'Fa diyez minör'], 0),
    ('Re majörün ilgili minörü hangisidir?',
     ['Si minör', 'Re minör', 'Mi minör', 'Fa diyez minör'], 0),
    ('Fa majörün ilgili minörü hangisidir?',
     ['Do minör', 'Re minör', 'Fa diyez minör', 'Si minör'], 1),
    ('Si bemol majörün ilgili minörü hangisidir?',
     ['Do diyez minör', 'Sol minör', 'Fa diyez minör', 'Mi minör'], 1),
    ('La majörün ilgili minörü hangisidir?',
     ['Mi minör', 'Fa diyez minör', 'Do diyez minör', 'Do minör'], 1),
    ('Mi majörün ilgili minörü hangisidir?',
     ['Do diyez minör', 'Do minör', 'Mi minör', 'Re minör'], 0),
    ('Mi bemol majörün ilgili minörü hangisidir?',
     ['Re minör', 'Do minör', 'Mi minör', 'Sol minör'], 1),
    ('Do majörün donanımında ne bulunur?',
     ['3 diyez', '1 diyez', 'Yok', '2 bemol'], 2),
    ('Sol majörün donanımında ne bulunur?',
     ['4 diyez', '1 diyez', '3 diyez', 'Yok'], 1),
    ('Re majörün donanımında ne bulunur?',
     ['3 diyez', '1 bemol', '1 diyez', '2 diyez'], 3),
    ('La majörün donanımında ne bulunur?',
     ['3 bemol', '4 diyez', '2 diyez', '3 diyez'], 3),
    ('Mi majörün donanımında ne bulunur?',
     ['2 diyez', 'Yok', '4 diyez', '1 diyez'], 2),
    ('Si majörün donanımında ne bulunur?',
     ['3 bemol', '1 diyez', '3 diyez', '5 diyez'], 3),
    ('Fa majörün donanımında ne bulunur?',
     ['1 diyez', '2 diyez', '3 bemol', '1 bemol'], 3),
    ('Si bemol majörün donanımında ne bulunur?',
     ['2 bemol', '1 bemol', '4 diyez', '3 diyez'], 0),
    ('Mi bemol majörün donanımında ne bulunur?',
     ['3 bemol', 'Yok', '2 bemol', '3 diyez'], 0),
    ('La bemol majörün donanımında ne bulunur?',
     ['4 bemol', '2 bemol', '3 bemol', '1 bemol'], 0),
    ('Re bemol majörün donanımında ne bulunur?',
     ['1 diyez', '5 bemol', '2 bemol', '1 bemol'], 1),
    ('Do majör akorunun sesleri hangileridir?',
     ['La-Do-Mi', 'Sol-Si-Re', 'La-Do#-Mi', 'Do-Mi-Sol'], 3),
    ('Fa majör akorunun sesleri hangileridir?',
     ['Fa-La-Do', 'Re-Fa#-La', 'La-Do-Mi', 'Re-Fa-La'], 0),
    ('Sol majör akorunun sesleri hangileridir?',
     ['Fa-La-Do', 'Sol-Si-Re', 'Sol-Sib-Re', 'Sib-Re-Fa'], 1),
    ('Re majör akorunun sesleri hangileridir?',
     ['Re-Fa-La', 'Do-Mib-Sol', 'Re-Fa#-La', 'La-Do-Mi'], 2),
    ('La majör akorunun sesleri hangileridir?',
     ['La-Do-Mi', 'La-Do#-Mi', 'Sol-Si-Re', 'Fa-La-Do'], 1),
    ('Mi majör akorunun sesleri hangileridir?',
     ['Mi-Sol#-Si', 'Sol-Si-Re', 'Do-Mib-Sol', 'Do-Mi-Sol'], 0),
    ('Si bemol majör akorunun sesleri hangileridir?',
     ['Re-Fa-La', 'Si-Re-Fa#', 'Sol-Si-Re', 'Sib-Re-Fa'], 3),
    ('La minör akorunun sesleri hangileridir?',
     ['Sol-Sib-Re', 'Si-Re-Fa#', 'Sol-Si-Re', 'La-Do-Mi'], 3),
    ('Re minör akorunun sesleri hangileridir?',
     ['Re-Fa-La', 'Si-Re-Fa#', 'La-Do-Mi', 'Mi-Sol#-Si'], 0),
    ('Mi minör akorunun sesleri hangileridir?',
     ['Re-Fa-La', 'Mi-Sol-Si', 'Sol-Si-Re', 'Sol-Sib-Re'], 1),
    ('Si minör akorunun sesleri hangileridir?',
     ['Do-Mi-Sol', 'Sol-Sib-Re', 'Sol-Si-Re', 'Si-Re-Fa#'], 3),
    ('Sol minör akorunun sesleri hangileridir?',
     ['Fa-La-Do', 'Do-Mib-Sol', 'Si-Re-Fa#', 'Sol-Sib-Re'], 3),
    ('Do minör akorunun sesleri hangileridir?',
     ['Do-Mib-Sol', 'Re-Fa-La', 'Sol-Si-Re', 'Sib-Re-Fa'], 0),
    ('Notanın adını ve sesinin yüksekliğini belirlemeye yarayan baştaki işaret nedir?',
     ['Es', 'Nokta', 'Anahtar', 'Bağ'], 2),
    ('Dizeğe sığmayan notalar için ne kullanılır?',
     ['Ek çizgi', 'Ölçü çizgisi', 'Uzatma bağı', 'Bitiş çizgisi'], 0),
    ('Dörtlük es kaç dörtlük vuruşluk sessizliktir?',
     ['4', '2', '1', '3'], 2),
    ('İkilik es kaç dörtlük vuruşluk sessizliktir?',
     ['2', '1', '3', '4'], 0),
    ('Sekizlik es kaç dörtlük vuruşluk sessizliktir?',
     ['Yarım', '1', '2', '4'], 0),
    ('Onaltılık nota kaç bayrak taşır?',
     ['3', '2', '1', '4'], 1),
    ('İçi boş ve saplı nota hangisidir?',
     ['Birlik', 'İkilik', 'Dörtlük', 'Sekizlik'], 1),
    ('İçi boş ve sapsız nota hangisidir?',
     ['Onaltılık', 'Dörtlük', 'İkilik', 'Birlik'], 3),
    ('İçi dolu, saplı ve bayraksız nota hangisidir?',
     ['Sekizlik', 'İkilik', 'Birlik', 'Dörtlük'], 3),
    ('Do anahtarı hangi çalgının notasında sıkça kullanılır?',
     ['Trompet', 'Flüt', 'Viyola', 'Keman'], 2),
    ('Şarkıda tekrar tekrar dönen bölüme ne denir?',
     ['Giriş', 'Nakarat', 'Köprü', 'Final'], 1),
    ('Farklı ses partilerinin birlikte söylediği topluluğa ne denir?',
     ['Resital', 'Düet', 'Koro', 'Solist'], 2),
    ('Tek bir sanatçının ya da küçük bir grubun verdiği dinletiye ne denir?',
     ['Beste', 'Resital', 'Prova', 'Etüt'], 1),
    ('Konser öncesi yapılan çalışmaya ne denir?',
     ['Taksim', 'Prova', 'Final', 'Resital'], 1),
    ('Bir eseri ilk kez görerek çalmaya veya okumaya ne denir?',
     ['Deşifre', 'Doğaçlama', 'Beste', 'Akort'], 0),
    ('Çalgının seslerini doğru yüksekliğe ayarlamaya ne denir?',
     ['Aranje', 'Deşifre', 'Prova', 'Akort'], 3),
    ('Hazırlıksız, o anda müzik üretmeye ne denir?',
     ['Prova', 'Deşifre', 'Akort', 'Doğaçlama'], 3),
    ('Akort için kullanılan U biçimli metal araç hangisidir?',
     ['Baget', 'Mızrap', 'Metronom', 'Diyapazon'], 3),
    ('Orkestra şefinin elinde tuttuğu ince çubuğa ne denir?',
     ['Arşe', 'Baget', 'Pedal', 'Mızrap'], 1),
    ('Keman çalarken kullanılan yaya ne ad verilir?',
     ['Baget', 'Diyapazon', 'Arşe', 'Mızrap'], 2),
]

# ==========================================
# ARKA PLAN PARÇACIKLARI
# ==========================================

particles = []

for _ in range(55):

    particles.append({

        "x": random.randint(0, W),
        "y": random.randint(0, H),

        "speed": random.uniform(0.3, 1.3),

        "size": random.randint(2, 4),

        "color": random.choice([
            PURPLE, PINK, CYAN
        ])

    })

# ==========================================
# YARDIMCI FONKSİYONLAR
# ==========================================

def draw_text(value, x, y, f=font, color=WHITE, center=False):

    img = f.render(str(value), True, color)

    if center:

        screen.blit(
            img,
            (x-img.get_width()//2,
             y-img.get_height()//2)
        )

    else:

        screen.blit(img, (x, y))


def draw_fit(value, x, y, max_width, f=font, color=WHITE):

    img = f.render(str(value), True, color)

    if img.get_width() > max_width:

        ratio = max_width/img.get_width()

        img = pygame.transform.smoothscale(
            img,
            (max_width, int(img.get_height()*ratio))
        )

    screen.blit(img, img.get_rect(center=(x, y)))


def draw_panel(rect, color=PANEL, border=None):

    pygame.draw.rect(
        screen, color, rect,
        border_radius=18
    )

    if border:

        pygame.draw.rect(
            screen, border, rect,
            2, border_radius=18
        )


def draw_button(label, rect, color=PURPLE):

    r = pygame.Rect(rect)

    active = r.collidepoint(
        pygame.mouse.get_pos()
    )

    c = color

    if active:

        c = tuple(
            min(255, int(v*1.18))
            for v in color
        )

    pygame.draw.rect(
        screen, c, r,
        border_radius=15
    )

    draw_text(
        label,
        r.centerx,
        r.centery,
        font,
        WHITE,
        True
    )

    return r.collidepoint(
        pygame.mouse.get_pos()
    )


# ==========================================
# ARKA PLAN
# ==========================================

def draw_background():

    screen.fill(BG)

    pygame.draw.circle(
        screen,
        (31, 23, 76),
        (70, 110),
        180
    )

    pygame.draw.circle(
        screen,
        (22, 35, 85),
        (1050, 650),
        210
    )

    for p in particles:

        p["y"] -= p["speed"]

        if p["y"] < -10:

            p["y"] = H + 10

            p["x"] = random.randint(0, W)

        pygame.draw.circle(
            screen,
            p["color"],
            (int(p["x"]), int(p["y"])),
            p["size"]
        )


# ==========================================
# HEADER VE MARKET BUTONU
# ==========================================

def draw_header():

    draw_panel((25, 20, 1050, 70))

    draw_text(
        "TuzMüzik",
        55, 35,
        big,
        PURPLE
    )

    draw_text(
        "Tuzluk ve Müzik",
        340, 47,
        small,
        MUTED
    )

    draw_button(
        "MARKET",
        (650, 30, 145, 48),
        PINK
    )

    draw_text(
        f"{score} PUAN",
        870, 43,
        font,
        YELLOW
    )

    draw_text(
        f"{candies} SEKER",
        980, 43,
        font,
        CYAN
    )


# ==========================================
# 3D MATEMATİK
# ==========================================

def rotate_3d(point, axis_a, axis_b, angle):

    p = pygame.Vector3(point)

    a = pygame.Vector3(axis_a)
    b = pygame.Vector3(axis_b)

    axis = (b-a).normalize()

    v = p-a

    rotated = (

        v*math.cos(angle)

        + axis.cross(v)*math.sin(angle)

        + axis*axis.dot(v)*(1-math.cos(angle))

    )

    return a+rotated


def project_3d(point, center):

    focal = 750

    factor = focal/(focal+point.z)

    x = center[0]+point.x*factor

    y = center[1]+point.y*factor-point.z*0.55

    return int(x), int(y)


# ==========================================
# 3D TUZLUK
# ==========================================

def draw_tuzluk(progress, color):

    cx, cy = 550, 380

    size = 150

    corners = [

        (-size, -size, 0),

        (size, -size, 0),

        (size, size, 0),

        (-size, size, 0)

    ]

    middle = (0, 0, 0)

    faces = [

        (0, 1),

        (1, 2),

        (2, 3),

        (3, 0)

    ]

    face_colors = [

        color,

        tuple(max(0, int(c*0.75)) for c in color),

        tuple(max(0, int(c*0.55)) for c in color),

        tuple(min(255, int(c*1.15)) for c in color)

    ]

    # YER GÖLGESİ

    pygame.draw.ellipse(
        screen,
        (5, 7, 20),
        (385, 505, 330, 60)
    )

    for i, (a_index, b_index) in enumerate(faces):

        a = pygame.Vector3(corners[a_index])

        b = pygame.Vector3(corners[b_index])

        c = pygame.Vector3(middle)

        delay = i*0.08

        local = max(
            0,
            min(1, progress*1.35-delay)
        )

        local = local*local*(3-2*local)

        angle = local*math.radians(75)

        rotated = rotate_3d(
            c,
            a,
            b,
            angle
        )

        points_3d = [
            a,
            b,
            rotated
        ]

        points_2d = [

            project_3d(p, (cx, cy))

            for p in points_3d

        ]

        # GÖLGE

        shadow = [

            (x+7, y+10)

            for x, y in points_2d

        ]

        pygame.draw.polygon(
            screen,
            (5, 7, 20),
            shadow
        )

        # KAĞIT

        pygame.draw.polygon(
            screen,
            face_colors[i],
            points_2d
        )

        pygame.draw.polygon(
            screen,
            WHITE,
            points_2d,
            3
        )

        # KAT ÇİZGİSİ

        pygame.draw.line(
            screen,
            WHITE,
            points_2d[0],
            points_2d[2],
            2
        )

    pygame.draw.circle(
        screen,
        WHITE,
        (cx, cy),
        7
    )


# ==========================================
# NOTA ÇİZİMİ
# ==========================================

def draw_note(x, y, size, kind=4, color=WHITE):

    pygame.draw.ellipse(
        screen,
        color,
        (x, y, size, size*0.65)
    )

    if kind == 2:

        pygame.draw.ellipse(
            screen,
            BG,
            (
                x+size*0.2,
                y+size*0.12,
                size*0.6,
                size*0.4
            )
        )

    if kind != 1:

        pygame.draw.line(
            screen,
            color,
            (x+size*0.85, y),
            (x+size*0.85, y-size*2),
            max(2, size//8)
        )

    if kind in (8, 16):

        count = 1 if kind == 8 else 2

        for i in range(count):

            offset = i*size*0.45

            pygame.draw.line(
                screen,
                color,
                (x+size*0.85, y-size*2+offset),
                (x+size*1.5, y-size*1.3+offset),
                4
            )


# ==========================================
# SORU SEÇİMİ
# ==========================================

def new_question():

    global current_question
    global answered
    global message

    available = [

        q for q in questions

        if q not in used_questions

    ]

    if not available:

        used_questions.clear()

        available = questions[:]

    current_question = random.choice(available)

    used_questions.append(current_question)

    answered = False

    message = ""


# ==========================================
# RENK SEÇİMİ
# ==========================================

def draw_color_screen():

    draw_background()
    draw_header()

    draw_text(
        "ÖNCE BİR RENK SEÇ!",
        550, 155,
        big,
        WHITE,
        True
    )

    draw_text(
        "Tuzluğun hangi renkte açılsın?",
        550, 210,
        font,
        MUTED,
        True
    )

    pulse = 1+math.sin(
        pygame.time.get_ticks()/500
    )*0.025

    draw_tuzluk(0, PURPLE)

    positions = [

        ("PEMBE", 220),

        ("MOR", 440),

        ("TURKUAZ", 660),

        ("SARI", 880)

    ]

    for name, x in positions:

        color = COLORS[name]

        pygame.draw.circle(
            screen,
            color,
            (x, 585),
            35
        )

        pygame.draw.circle(
            screen,
            WHITE,
            (x, 585),
            35,
            3
        )

        draw_text(
            name,
            x, 645,
            small,
            WHITE,
            True
        )


# ==========================================
# SAYI SEÇİMİ
# ==========================================

def draw_number_screen():

    draw_background()
    draw_header()

    text_color = COLORS[selected_color]

    draw_text(
        "ŞİMDİ BİR SAYI SEÇ!",
        550, 155,
        big,
        WHITE,
        True
    )

    draw_text(
        "1 ile 8 arasında bir sayı seç.",
        550, 210,
        font,
        MUTED,
        True
    )

    draw_tuzluk(0, text_color)

    for i in range(8):

        x = 215+(i%4)*225

        y = 535+(i//4)*90

        rect = pygame.Rect(
            x-45,
            y-30,
            90,
            60
        )

        pygame.draw.rect(
            screen,
            text_color,
            rect,
            border_radius=14
        )

        draw_text(
            i+1,
            x, y,
            medium,
            WHITE,
            True
        )


# ==========================================
# AÇILMA ANİMASYONU
# ==========================================

def draw_animation():

    draw_background()
    draw_header()

    draw_text(
        "TUZLUK AÇILIYOR...",
        550, 145,
        big,
        WHITE,
        True
    )

    cycle = fold_progress*selected_number

    local = cycle%1

    if int(cycle)%2 == 1:

        local = 1-local

    local = local*local*(3-2*local)

    draw_tuzluk(
        local,
        COLORS[selected_color]
    )

    pygame.draw.rect(
        screen,
        PANEL2,
        (300, 570, 500, 14),
        border_radius=10
    )

    pygame.draw.rect(
        screen,
        CYAN,
        (
            300,
            570,
            int(500*fold_progress),
            14
        ),
        border_radius=10
    )

    draw_text(
        f"{selected_number} HAREKET",
        550, 620,
        medium,
        COLORS[selected_color],
        True
    )


# ==========================================
# SORU EKRANI
# ==========================================

def draw_question_screen():

    draw_background()
    draw_header()

    draw_text(
        "MÜZİK SORUSU",
        550, 140,
        big,
        WHITE,
        True
    )

    draw_note(180, 160, 22, 8, CYAN)

    draw_note(880, 160, 22, 16, PINK)

    draw_panel(
        (100, 210, 900, 140),
        PANEL,
        COLORS[selected_color]
    )

    draw_fit(
        current_question[0],
        550, 280,
        860,
        medium
    )

    option_rects = []

    for i, answer in enumerate(current_question[1]):

        x = 145 if i%2 == 0 else 575

        y = 390 if i < 2 else 495

        rect = pygame.Rect(
            x, y, 380, 75
        )

        color = PANEL

        if answered and i == current_question[2]:

            color = (30, 125, 90)

        pygame.draw.rect(
            screen,
            color,
            rect,
            border_radius=17
        )

        pygame.draw.rect(
            screen,
            COLORS[selected_color],
            rect,
            2,
            border_radius=17
        )

        draw_text(
            ["A", "B", "C", "D"][i],
            x+35,
            y+37,
            medium,
            COLORS[selected_color],
            True
        )

        draw_fit(
            answer,
            x+215,
            y+37,
            300
        )

        option_rects.append(rect)

    if answered:

        draw_fit(
            message,
            550, 610,
            1000,
            medium,
            GREEN if "+2" in message else RED
        )

        draw_button(
            "SONRAKİ SORU",
            (410, 650, 280, 55),
            GREEN
        )

    else:

        draw_text(
            "Doğru cevap +2 puan, yanlış cevap -1 puan!",
            550, 610,
            small,
            MUTED,
            True
        )

    return option_rects


# ==========================================
# MARKET
# ==========================================

def draw_market():

    draw_background()
    draw_header()

    draw_text(
        "ŞEKER MARKETİ",
        550, 145,
        big,
        WHITE,
        True
    )

    draw_text(
        "Puanlarını tatlı ödüllere dönüştür!",
        550, 200,
        font,
        MUTED,
        True
    )

    draw_panel(
        (330, 245, 440, 290),
        PANEL,
        PINK
    )

    # ŞEKER ÇİZİMİ

    pygame.draw.circle(
        screen,
        PINK,
        (550, 355),
        48
    )

    pygame.draw.polygon(
        screen,
        CYAN,
        [
            (502, 355),
            (470, 330),
            (470, 380)
        ]
    )

    pygame.draw.polygon(
        screen,
        CYAN,
        [
            (598, 355),
            (630, 330),
            (630, 380)
        ]
    )

    draw_text(
        "1 TATLI ŞEKER",
        550, 440,
        medium,
        WHITE,
        True
    )

    draw_text(
        "50 PUAN",
        550, 485,
        font,
        YELLOW,
        True
    )

    draw_button(
        "SEKER SATIN AL",
        (410, 555, 280, 60),
        PINK
    )

    draw_button(
        "GERİ DÖN",
        (440, 640, 220, 50),
        PURPLE
    )

    if market_message:

        draw_text(
            market_message,
            550, 615,
            small,
            GREEN if "ALDIN" in market_message else RED,
            True
        )


# ==========================================
# OYUN DÖNGÜSÜ
# ==========================================

async def main():

    global state, previous_state, selected_color, selected_number
    global fold_progress, answered, score, candies
    global message, market_message

    running = True

    option_rects = []

    while running:

        dt = clock.tick(60)

        # ANİMASYON

        if state == "opening":

            fold_progress += dt/1800

            if fold_progress >= 1:

                fold_progress = 1

                new_question()

                state = "question"

        # EKRAN

        if state == "color":

            draw_color_screen()

        elif state == "number":

            draw_number_screen()

        elif state == "opening":

            draw_animation()

        elif state == "question":

            option_rects = draw_question_screen()

        elif state == "market":

            draw_market()

        pygame.display.flip()

        # OLAYLAR

        for event in pygame.event.get():

            if event.type == pygame.QUIT:

                running = False

            if event.type == pygame.KEYDOWN:

                if event.key == pygame.K_ESCAPE:

                    if state == "market":

                        state = previous_state

                    elif state != "color":

                        state = "color"

            if event.type == pygame.MOUSEBUTTONDOWN:

                pos = event.pos

                # MARKET HER EKRANDA

                if pygame.Rect(
                    650, 30, 145, 48
                ).collidepoint(pos):

                    if state != "market":

                        previous_state = state

                        state = "market"

                    continue

                # RENK SEÇİMİ

                if state == "color":

                    positions = [

                        ("PEMBE", 220),

                        ("MOR", 440),

                        ("TURKUAZ", 660),

                        ("SARI", 880)

                    ]

                    for name, x in positions:

                        if math.dist(
                            pos, (x, 585)
                        ) < 42:

                            selected_color = name

                            state = "number"

                # SAYI SEÇİMİ

                elif state == "number":

                    for i in range(8):

                        x = 215+(i%4)*225

                        y = 535+(i//4)*90

                        rect = pygame.Rect(
                            x-45,
                            y-30,
                            90,
                            60
                        )

                        if rect.collidepoint(pos):

                            selected_number = i+1

                            fold_progress = 0

                            state = "opening"

                # SORU

                elif state == "question":

                    if not answered:

                        for i, rect in enumerate(option_rects):

                            if rect.collidepoint(pos):

                                answered = True

                                if i == current_question[2]:

                                    score += 2

                                    message = "DOGRU! +2 PUAN!"

                                else:

                                    penalty = min(1, score)

                                    score -= penalty

                                    correct = current_question[1][
                                        current_question[2]
                                    ]

                                    message = (
                                        f"YANLIS! -{penalty} PUAN! "
                                        f"Dogru cevap: {correct}"
                                    )

                    elif pygame.Rect(
                        410, 650, 280, 55
                    ).collidepoint(pos):

                        state = "color"

                # MARKET

                elif state == "market":

                    if pygame.Rect(
                        410, 555, 280, 60
                    ).collidepoint(pos):

                        if score >= 50:

                            score -= 50

                            candies += 1

                            market_message = "SEKER ALDIN!"

                        else:

                            market_message = "YETERSIZ PUAN!"

                    elif pygame.Rect(
                        440, 640, 220, 50
                    ).collidepoint(pos):

                        state = previous_state

        await asyncio.sleep(0)


asyncio.run(main())
