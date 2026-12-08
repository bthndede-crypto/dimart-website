"""Sayfaları ortak başlık/altlık ile public/ altına üretir: python3 tools/build.py"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blog import YAZILAR  # noqa: E402
from bolge import BOLGELER, DIGER  # noqa: E402
from hizmet import HIZMET_SAYFALARI  # noqa: E402
from projeler import GENISLIKLER, VITRIN, PROJELER as PROJE_FOTO  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent / "public"
SITE = "https://dimartmimarlik.com"

FIRMA = {
    "unvan": "Dimart Mimarlık ve Müteahhitlik A.Ş.",
    "adres": "Eyüp Sultan Mah. Elmaksan Sk. No:14",
    "ilce": "Sancaktepe",
    "il": "İstanbul",
    "pk": "34654",
    "tel": "+90 532 499 60 96",
    "tel_link": "+905324996096",
    "eposta": "info@dimartmimarlik.com",
}
# Hollanda ofisi
NL = {"adres": "Hogenbos 14", "pk": "5864 CL", "il": "Meerlo", "ulke": "Nederland", "tel": "+31 6 29 23 17 11", "tel_link": "+31629231711"}
INSTAGRAM = "https://www.instagram.com/dimart.mimarlik/"
HARITA = "https://www.google.com/maps/search/?api=1&query=Elmaksan+Sk.+No%3A14+Sancaktepe+%C4%B0stanbul"
HARITA_NL = "https://www.google.com/maps/search/?api=1&query=Hogenbos+14%2C+5864+CL+Meerlo"

NAV = [("studyo", "Stüdyo"), ("hizmetler", "Hizmetler"), ("projeler", "Projeler"), ("iletisim", "İletişim")]

# Aynı sayfanın dillerdeki karşılıkları (hreflang ve dil düğmesi)
DILLER = ["tr", "en", "nl"]
ESLER = [
    {"tr": "", "en": "en/", "nl": "nl/"},
    {"tr": "studyo/", "en": "en/studio/", "nl": "nl/studio/"},
    {"tr": "hizmetler/", "en": "en/services/", "nl": "nl/diensten/"},
    {"tr": "projeler/", "en": "en/projects/", "nl": "nl/projecten/"},
    {"tr": "iletisim/", "en": "en/contact/", "nl": "nl/contact/"},
    {"tr": "kvkk/", "en": "en/privacy/", "nl": "nl/privacy/"},
]
HIZMET_YOL = {"tr": "hizmetler/", "en": "en/services/", "nl": "nl/diensten/"}
ESLER += [{d: f"{HIZMET_YOL[d]}{_h.get(d, {}).get('slug', _h['slug'])}/" for d in ("tr", "en", "nl")} for _h in HIZMET_SAYFALARI if "en" in _h]
ESLER += [{"tr": f"projeler/{_p['slug']}/", "en": f"en/projects/{_p['slug']}/", "nl": f"nl/projecten/{_p['slug']}/"}
          for _p in PROJE_FOTO]

# Kabuktaki (başlık, menü, altlık) metinler
METIN = {
    "tr": {"locale": "tr_TR", "atla": "İçeriğe geç", "muzikle": "Müzikle girin", "sessiz": "Sessiz girin",
           "ana": "Dimart Mimarlık ana sayfa", "il": "Türkiye · Hollanda", "slogan": ("/assets/slogan-acik.webp", 520, 102), "util": "Çizim masası ve müzik",
           "masa_t": "Planınızı çizin, 3B görün", "masa": "Çizim masası", "muzik_t": "Müziği aç ya da kapat",
           "muzik": "Müzik", "acik": "Müzik açık", "kapali": "Müzik kapalı", "cta": "Projenizi konuşalım",
           "iletisim": "/iletisim/", "menu": "Menü", "kapat": "Kapat", "anamenu": "Ana menü",
           "f_il": "İletişim", "f_big": 'Projenizi <span class="y">konuşalım.</span>', "tel": "telefon",
           "eposta": "e-posta", "ofis": "ofis", "harita": "harita", "harita_ac": (("Türkiye", HARITA), ("Hollanda", HARITA_NL)),
           "altmenu": "Alt menü", "disiplin": "Mimarlık · İç mimarlık · İnşaat", "gizlilik": ("/kvkk/", "KVKK ve gizlilik"),
           "muzik_k": "Müzik", "yorum": "yorum", "lisans": "deed.tr", "konum": "Konum", "anasayfa": "Ana sayfa"},
    "en": {"locale": "en_US", "atla": "Skip to content", "muzikle": "Enter with music", "sessiz": "Enter quietly",
           "ana": "Dimart Architecture home", "il": "Türkiye · Netherlands", "slogan": ("/assets/slogan-acik-en.webp", 650, 92), "util": "Drawing table and music",
           "masa_t": "Sketch your plan and see it in 3D (Turkish)", "masa": "Drawing table", "muzik_t": "Turn the music on or off",
           "muzik": "Music", "acik": "Music on", "kapali": "Music off", "cta": "Talk to us",
           "iletisim": "/en/contact/", "menu": "Menu", "kapat": "Close", "anamenu": "Main menu",
           "f_il": "Contact", "f_big": 'Let\'s talk about <span class="y">your project.</span>', "tel": "phone",
           "eposta": "email", "ofis": "office", "harita": "map", "harita_ac": (("Türkiye", HARITA), ("Netherlands", HARITA_NL)),
           "altmenu": "Footer menu", "disiplin": "Architecture · Interior design · Construction", "gizlilik": ("/en/privacy/", "Privacy"),
           "muzik_k": "Music", "yorum": "performed by", "lisans": "deed.en", "konum": "Breadcrumb", "anasayfa": "Home"},
    "nl": {"locale": "nl_NL", "atla": "Naar de inhoud", "muzikle": "Binnenkomen met muziek", "sessiz": "Stil binnenkomen",
           "ana": "Dimart Architectuur home", "il": "Turkije · Nederland", "slogan": ("/assets/slogan-acik-nl.webp", 580, 92), "util": "Tekentafel en muziek",
           "masa_t": "Teken uw plattegrond en bekijk hem in 3D (Turks)", "masa": "Tekentafel", "muzik_t": "Muziek aan of uit",
           "muzik": "Muziek", "acik": "Muziek aan", "kapali": "Muziek uit", "cta": "Laten we praten",
           "iletisim": "/nl/contact/", "menu": "Menu", "kapat": "Sluiten", "anamenu": "Hoofdmenu",
           "f_il": "Contact", "f_big": 'Laten we over uw project <span class="y">praten.</span>', "tel": "telefoon",
           "eposta": "e-mail", "ofis": "kantoren", "harita": "kaart", "harita_ac": (("Nederland", HARITA_NL), ("Turkije", HARITA)),
           "altmenu": "Voettekstmenu", "disiplin": "Architectuur · Interieurontwerp · Bouw", "gizlilik": ("/nl/privacy/", "Privacy"),
           "muzik_k": "Muziek", "yorum": "uitgevoerd door", "lisans": "deed.nl", "konum": "Kruimelpad", "anasayfa": "Home"},
}


def dil_of(path):
    for d in DILLER[1:]:
        if path.startswith(d + "/"):
            return d
    return "tr"


def es(path):
    """Sayfanın tüm dillerdeki karşılıkları (yoksa None)."""
    return next((g for g in ESLER if path in g.values()), None)

ORG = {
    "@type": ["GeneralContractor", "ProfessionalService"],
    "@id": f"{SITE}/#firma",
    "name": FIRMA["unvan"],
    "alternateName": "Dimart Mimarlık",
    "slogan": "Her şey bir çizgiyle başlar.",
    "description": "İstanbul merkezli mimarlık ve müteahhitlik firması. Mimari tasarım, iç mimarlık, villa ve konut inşaatı, tadilat ve renovasyon, proje ve ruhsat, anahtar teslim uygulama.",
    "url": f"{SITE}/",
    "logo": f"{SITE}/assets/dimart-logo.png",
    "image": f"{SITE}/assets/dimart-paylasim.jpg",
    "email": FIRMA["eposta"],
    "telephone": FIRMA["tel_link"],
    "address": [{
        "@type": "PostalAddress",
        "streetAddress": FIRMA["adres"],
        "addressLocality": FIRMA["ilce"],
        "addressRegion": FIRMA["il"],
        "postalCode": FIRMA["pk"],
        "addressCountry": "TR",
    }, {
        "@type": "PostalAddress",
        "streetAddress": NL["adres"],
        "addressLocality": NL["il"],
        "addressRegion": "Limburg",
        "postalCode": NL["pk"],
        "addressCountry": "NL",
    }],
    "hasMap": HARITA,
    "contactPoint": [
        {"@type": "ContactPoint", "telephone": FIRMA["tel_link"], "contactType": "customer service", "areaServed": "TR", "availableLanguage": ["tr", "en"]},
        {"@type": "ContactPoint", "telephone": NL["tel_link"], "contactType": "customer service", "areaServed": "NL", "availableLanguage": ["nl", "en", "tr"]},
    ],
    "sameAs": [INSTAGRAM],
    "areaServed": [{"@type": "Country", "name": "Türkiye"}, {"@type": "Country", "name": "Nederland"}],
    "knowsAbout": ["Mimari tasarım", "İç mimarlık", "Mimari proje", "İnşaat ruhsatı", "Konut inşaatı",
                   "Villa inşaatı", "Müstakil ev inşaatı", "Anahtar teslim inşaat", "Tadilat ve renovasyon",
                   "Ev ve daire tadilatı", "Mutfak ve banyo yenileme", "Ofis iç mimarisi",
                   "Mağaza, kafe ve restoran tasarımı", "Cephe yenileme", "Fuar standı tasarımı ve yapımı",
                   "Çift katlı fuar standı", "Yapı kullanma izni (iskân)"],
}

HIZMETLER = [
    ("MİM", "Mimari tasarım", "mimari-tasarim",
     "İhtiyaç analizi, konsept, avan proje ve 3B görselleştirme.",
     "Arsanın ya da mevcut yapının imkânlarını okuyarak işe başlarız. Yaşayacak ya da çalışacak kişilerin günlük akışını, bütçeyi ve imar koşullarını aynı masada değerlendirip konsepti ve avan projeyi birlikte şekillendiririz.",
     ["İhtiyaç programı", "İmar ve yerinde analiz", "Konsept tasarım", "Avan proje", "3B görselleştirme", "Malzeme ve renk kurgusu"]),
    ("İÇM", "İç mimarlık", "ic-mimarlik",
     "Konut, ofis ve ticari mekânlarda iç mekân tasarımı ve uygulaması.",
     "Mekânın ışığını, dokusunu ve kullanımını tek bir çizgide toplarız. Planlamadan mobilya tasarımına, aydınlatmadan malzeme seçimine kadar her kararı uygulama detayıyla birlikte veririz; çizdiğimiz her şeyi kendi ekibimizle uygularız.",
     ["Mekân planlama", "Özel mobilya tasarımı", "Aydınlatma kurgusu", "Malzeme seçimi", "Uygulama detayları", "Tadilat ve renovasyon"]),
    ("PRJ", "Proje ve ruhsat", "proje-ve-ruhsat",
     "Uygulama projeleri, disiplinler arası koordinasyon ve belediye ruhsat süreçleri.",
     "Mimari uygulama projesini statik, mekanik ve elektrik projeleriyle koordine ederek hazırlarız. Belediye başvurusundan ruhsatın alınmasına kadar süreci takip ederiz.",
     ["Mimari uygulama projesi", "Statik ve tesisat koordinasyonu", "Ruhsat dosyası", "Belediye süreç takibi", "Yapı denetim koordinasyonu", "İskân süreci"]),
    ("İNŞ", "İnşaat ve anahtar teslim", "insaat-anahtar-teslim",
     "Kaba ve ince inşaat, şantiye yönetimi, tek sözleşmeyle anahtar teslim.",
     "Çizimi yapan ekip şantiyeyi de yönetir. Tasarım ile uygulama arasında bilgi kaybı olmaz; takvim, bütçe ve kalite tek muhataptan takip edilir. İsterseniz tasarımdan iskâna kadar tüm işi tek sözleşmeyle üstleniriz.",
     ["Kaba inşaat", "İnce işler", "Şantiye yönetimi", "İş güvenliği", "Kalite kontrol", "Anahtar teslim"]),
]

# Uzmanlık alanları: aranan işler, sade dille (hizmetler sayfası + şema)
ALANLAR = [
    ("Villa ve müstakil ev inşaatı",
     "Arsadan anahtara: tasarım, ruhsat, kaba ve ince inşaat tek sözleşmede. Bahçe, havuz ve peyzaj dahil edilebilir."),
    ("Konut ve apartman projeleri",
     "Apartman ve küçük ölçekli konut projelerinde mimari proje, ruhsat ve uygulama."),
    ("Ev ve daire tadilatı",
     "Komple daire yenileme ve renovasyon: tesisat, elektrik, zemin, kapı ve doğramalar tek planla."),
    ("Mutfak ve banyo yenileme",
     "Islak hacimlerde yalıtım ve tesisat yenileme, ölçüye özel dolap ve tezgâh, kaplama ve vitrifiye seçimi."),
    ("Ofis iç mimarisi",
     "Çalışma düzeni, toplantı alanları, akustik ve aydınlatma; markanıza uygun, verimli ofisler."),
    ("Mağaza, kafe ve restoran tasarımı",
     "Ticari mekânlarda konsept, uygulama projesi ve kısa takvimli anahtar teslim uygulama."),
    ("Cephe ve dış mekân",
     "Cephe yenileme ve yalıtım, teras, bahçe ve giriş düzenlemeleri."),
]

SSS = [
    ("Dimart Mimarlık hangi hizmetleri veriyor?",
     "Mimari tasarım, iç mimarlık, proje ve ruhsat süreçleri, inşaat ve anahtar teslim uygulama. Tasarımdan teslime kadar tüm süreci tek ekip yürütür."),
    ("Dimart Mimarlık nerede?",
     "Ofislerimiz İstanbul'da ve Hollanda'nın Meerlo kentindedir. Açık adresler ve yol tarifi için İletişim sayfasına bakabilirsiniz; keşif ve şantiye yönetimi için projenin bulunduğu yere geliyoruz."),
    ("Villa ve müstakil ev inşaatı yapıyor musunuz?",
     "Evet. Villa ve müstakil ev projelerinde tasarımdan ruhsata, kaba inşaattan ince işlere kadar tüm süreci anahtar teslim olarak üstleniyoruz."),
    ("Ev ve daire tadilatı yapıyor musunuz?",
     "Evet. Komple daire yenileme, mutfak ve banyo yenileme ile tesisat ve zemin yenileme gibi tadilat ve renovasyon işlerini proje ve bütçe planıyla yürütüyoruz."),
    ("Sadece iç mimarlık hizmeti alabilir miyim?",
     "Evet. İç mimari tasarım ve uygulama projesini ayrı bir hizmet olarak da veriyoruz; isterseniz uygulamayı da kendi ekibimizle yaparız."),
    ("Tasarım ve inşaatı aynı firmaya yaptırmanın avantajı nedir?",
     "Çizimi yapan ekip uygulamayı da yürüttüğü için proje ile şantiye arasında bilgi kaybı olmaz; karar, takvim ve maliyet tek muhataptan takip edilir."),
    ("Bir projeye nasıl başlıyoruz?",
     "Önce yerinde keşif yapar, ihtiyacınızı ve bütçenizi dinleriz. Ardından kapsamı, süreci ve takvimi içeren bir öneri hazırlarız."),
    ("Dimart Mimarlık'a nasıl ulaşırım?",
     "Türkiye'den +90 532 499 60 96, Hollanda'dan +31 6 29 23 17 11 numaralı telefonlardan veya info@dimartmimarlik.com adresinden ulaşabilirsiniz."),
]

SUREC = [
    ("Keşif", "Arsa ya da mekânı yerinde görür, ihtiyacı ve bütçeyi netleştiririz."),
    ("Tasarım", "Konsepti ve avan projeyi birlikte şekillendiririz."),
    ("Proje ve ruhsat", "Uygulama projelerini hazırlar, izinleri alırız."),
    ("Uygulama", "Şantiyeyi kurar, işi takvime ve bütçeye göre yürütürüz."),
    ("Teslim", "Kontrolleri yapar, anahtarı ve belgeleri teslim ederiz."),
]




# Her hizmet için ince çizgili bir çizim ve malzeme dokusu: slug -> (malzeme, altyazı, çizim adı, svg)
CIZIMLER = {
    "mimari-tasarim": ("kagit", "Ön cephe · 1:100", "İki katlı bir konutun cephe çizimi", """
      <path pathLength="1" class="ln" d="M24 420 H376"/>
      <path pathLength="1" class="ln" d="M60 420 V270 H240 V420"/>
      <path pathLength="1" class="ln" d="M120 270 V160 H350 V270 H240"/>
      <path pathLength="1" class="ln" d="M330 270 V420"/>
      <path pathLength="1" class="ln" d="M150 186 H322 V244 H150 Z"/>
      <path pathLength="1" class="ln" d="M85 300 H150 V380 H85 Z M180 420 V318 H216 V420"/>
      <path pathLength="1" class="ln t" d="M207 186 V244 M265 186 V244 M117.5 300 V380"/>
      <path pathLength="1" class="ln t" d="M38 160 V420 M33 160 H43 M33 420 H43 M60 446 H350 M60 441 V451 M350 441 V451"/>
      <rect class="sq" x="116" y="156" width="8" height="8"/>
      <text x="205" y="468" text-anchor="middle">11.60</text>""", "0 0 400 500"),
    "ic-mimarlik": ("siva", "İç mekân · perspektif", "Kemerli açıklığı olan sade bir iç mekânın perspektif çizimi", """
      <path pathLength="1" class="ln" d="M110 150 H290 V330 H110 Z"/>
      <path pathLength="1" class="ln" d="M110 150 L10 40 M290 150 L390 40 M110 330 L10 470 M290 330 L390 470"/>
      <path pathLength="1" class="ln" d="M170 330 V235 A30 30 0 0 1 230 235 V330"/>
      <path pathLength="1" class="ln" d="M40 135 L82 160 L82 268 L40 298 Z"/>
      <path pathLength="1" class="ln t" d="M61 147 V283 M40 216 L82 214"/>
      <path pathLength="1" class="ln" d="M125 330 V306 H160 V330 M240 330 V306 H275 V330"/>
      <path pathLength="1" class="ln t" d="M150 330 L76 470 M180 330 L160 470 M220 330 L240 470 M250 330 L324 470"/>
      <path pathLength="1" class="ln t" d="M200 150 V196"/>
      <circle pathLength="1" class="ln" cx="200" cy="204" r="8"/>
      <rect class="sq" x="196" y="296" width="8" height="8"/>""", "0 0 400 500"),
    "proje-ve-ruhsat": ("beton", "Zemin kat planı · 1:50", "Bir konutun zemin kat plan çizimi", """
      <path pathLength="1" class="ln" d="M40 50 H360 V450 H40 Z"/>
      <path pathLength="1" class="ln t" d="M48 58 H352 V442 H48 Z"/>
      <path pathLength="1" class="ln" d="M200 50 V170 M200 220 V290 H260 M310 290 H360"/>
      <path pathLength="1" class="ln" d="M40 290 H140 M190 290 H200"/>
      <path pathLength="1" class="ln t" d="M200 170 A50 50 0 0 1 250 220 M140 290 A50 50 0 0 0 190 340 M260 290 A50 50 0 0 1 310 340"/>
      <path pathLength="1" class="ln t" d="M90 50 V42 M150 50 V42 M260 50 V42 M320 50 V42 M40 470 H360 M40 465 V475 M360 465 V475"/>
      <path pathLength="1" class="ln t" d="M230 340 H340 V430 H230 Z M240 350 H330 M240 360 H330 M240 370 H330 M240 380 H330 M240 390 H330 M240 400 H330 M240 410 H330 M240 420 H330"/>
      <rect class="sq" x="96" y="166" width="8" height="8"/>
      <text x="200" y="492" text-anchor="middle">9.20</text>""", "0 0 400 500"),
    "insaat-anahtar-teslim": ("mese", "Kesit A-A · 1:100", "Döşeme, kolon ve merdiveni gösteren bir yapı kesiti", """
      <path pathLength="1" class="ln" d="M20 400 H380"/>
      <path pathLength="1" class="ln t" d="M40 400 L60 420 M80 400 L100 420 M120 400 L140 420 M160 400 L180 420 M200 400 L220 420 M240 400 L260 420 M280 400 L300 420 M320 400 L340 420"/>
      <path pathLength="1" class="ln" d="M50 392 H350 V400 M50 392 V400 M50 282 H350 V292 H50 Z M50 172 H350 V182 H50 Z M40 62 H360 V72 H40 Z"/>
      <path pathLength="1" class="ln" d="M70 392 V292 M84 392 V292 M316 392 V292 M330 392 V292 M70 282 V182 M84 282 V182 M316 282 V182 M330 282 V182 M70 172 V72 M84 172 V72 M316 172 V72 M330 172 V72"/>
      <path pathLength="1" class="ln t" d="M150 392 L250 292 M150 392 V382 H160 V372 H170 V362 H180 V352 H190 V342 H200 V332 H210 V322 H220 V312 H230 V302 H240 V292"/>
      <path pathLength="1" class="ln t" d="M120 202 H270 V262 H120 Z M195 202 V262 M120 92 H270 V152 H120 Z M195 92 V152"/>
      <path pathLength="1" class="ln t" d="M40 62 V44 H360 V62"/>
      <rect class="sq" x="73" y="62" width="8" height="8"/>
      <text x="364" y="290">+3.00</text>""", "0 0 400 500"),
    "fuar-standi": ("mese", "Stant görünüşü · 1:50", "Üst katı ve karşılama tezgahı olan çift katlı bir fuar standının görünüş çizimi", """
      <path pathLength="1" class="ln" d="M20 430 H380"/>
      <path pathLength="1" class="ln" d="M40 420 H360 V430 M40 420 V430"/>
      <path pathLength="1" class="ln" d="M40 150 H360 V176 H40 Z"/>
      <path pathLength="1" class="ln" d="M58 420 V176 M72 420 V176 M328 420 V176 M342 420 V176"/>
      <path pathLength="1" class="ln" d="M72 262 H328 V274 H72 Z"/>
      <path pathLength="1" class="ln t" d="M72 262 V222 H328 V262 M110 262 V222 M150 262 V222 M190 262 V222 M230 262 V222 M270 262 V222 M310 262 V222"/>
      <path pathLength="1" class="ln t" d="M92 420 L160 274 M92 420 H104 V405 H111 V390 H118 V375 H125 V360 H132 V345 H139 V330 H146 V315 H153 V300 H160 V274"/>
      <path pathLength="1" class="ln" d="M226 420 V362 H306 V420 M220 362 H312"/>
      <path pathLength="1" class="ln t" d="M180 420 V300 H212 V420 M90 186 L84 198 M150 186 L144 198 M250 186 L256 198 M310 186 L316 198 M150 176 V186 M250 176 V186 M90 176 V186 M310 176 V186"/>
      <rect class="sq" x="196" y="159" width="8" height="8"/>
      <text x="200" y="462" text-anchor="middle">12.00</text>""", "0 0 400 500"),
}


def _aks(boxes, extra):
    """Basit aksonometrik çizim: görünen kenarlar + yüzeyde çizgiler."""
    import math
    c30, s30, k = math.cos(math.radians(30)), .5, 17

    def P(x, y, z):
        return f"{200 + (x - y) * c30 * k:.1f} {265 + (x + y) * s30 * k - z * k:.1f}"
    out = []
    for x0, x1, y0, y1, z0, z1 in boxes:
        d = (f"M{P(x0,y0,z1)} L{P(x1,y0,z1)} L{P(x1,y1,z1)} L{P(x0,y1,z1)} Z "
             f"M{P(x1,y0,z1)} L{P(x1,y0,z0)} L{P(x1,y1,z0)} L{P(x0,y1,z0)} L{P(x0,y1,z1)} "
             f"M{P(x1,y1,z1)} L{P(x1,y1,z0)}")
        out.append(f'<path pathLength="1" class="ln" d="{d}"/>')
    for cls, pts in extra:
        out.append(f'<path pathLength="1" class="ln{cls}" d="' + " ".join(
            ("M" if i == 0 else "L") + P(*q) for i, q in enumerate(pts)) + '"/>')
    return "\n      " + "\n      ".join(out)


ESKIZ = _aks(
    [(0, 10, 0, 6, 0, 3.2), (-2, 7, 1, 7, 3.2, 6.2)],
    [(" t", [(-2, 7, 4), (7, 7, 4)]), (" t", [(-2, 7, 5.6), (7, 7, 5.6)]),
     (" t", [(1, 7, 4), (1, 7, 5.6)]), (" t", [(4, 7, 4), (4, 7, 5.6)]),
     ("", [(10, 2, 0), (10, 2, 2.4), (10, 3.6, 2.4), (10, 3.6, 0)]),
     (" t", [(10, 4.4, .8), (10, 4.4, 2.4), (10, 5.6, 2.4), (10, 5.6, .8), (10, 4.4, .8)]),
     (" t", [(11.5, -1, 0), (11.5, 8.5, 0)]), (" t", [(-3, 8.5, 0), (11.5, 8.5, 0)])])


CIZIMLER["eskiz"] = ("traverten", "Eskiz · aksonometri", "Konsol üst katlı bir konutun aksonometrik eskizi",
                      ESKIZ + '\n      <rect class="sq" x="255" y="343" width="8" height="8"/>', "0 0 400 500")


def kucuk(t, lang="tr"):
    """Türkçe doğru küçük harf: I→ı, İ→i."""
    if lang == "tr":
        t = t.replace("I", "ı").replace("İ", "i")
    return t.lower()


def esc_attr(t):
    return t.replace('"', "&quot;")


def surum(ad):
    # dosya değişince adresi de değişir; tarayıcı ve Cloudflare eski sürümü göstermez
    import hashlib
    return hashlib.md5((ROOT / "assets" / ad).read_bytes()).hexdigest()[:8]


def head(title, desc, path, ld, page):
    url = f"{SITE}/{path}"
    lang = dil_of(path)
    m = METIN[lang]
    grup = es(path)
    alt = ""
    if grup is not None:
        alt = "".join(f'<link rel="alternate" hreflang="{d}" href="{SITE}/{grup[d]}">\n' for d in DILLER)
        alt += f'<link rel="alternate" hreflang="x-default" href="{SITE}/{grup["tr"]}">\n'
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{esc_attr(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
{alt}<meta property="og:type" content="website">
<meta property="og:locale" content="{m['locale']}">
<meta property="og:site_name" content="Dimart Mimarlık">
<meta property="og:title" content="{esc_attr(title)}">
<meta property="og:description" content="{esc_attr(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/assets/dimart-paylasim.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Dimart Mimarlık">
<meta name="msvalidate.01" content="7CF4CEBF4ED658A86E675507A2B6D623">
<meta name="theme-color" content="#100E0C">
<meta name="color-scheme" content="dark">
<link rel="icon" href="/favicon.ico?v={surum('dimart-favicon.svg')}" sizes="48x48">
<link rel="icon" href="/assets/dimart-favicon.svg?v={surum('dimart-favicon.svg')}" type="image/svg+xml">
<link rel="icon" href="/assets/dimart-favicon-96.png?v={surum('dimart-favicon.svg')}" type="image/png" sizes="96x96">
<link rel="icon" href="/assets/dimart-favicon-192.png?v={surum('dimart-favicon.svg')}" type="image/png" sizes="192x192">
<link rel="manifest" href="/site.webmanifest">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png?v={surum('dimart-favicon.svg')}">
<link rel="preload" href="/assets/fonts/montserrat-latin-2f5adf.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fonts/fonts.css">
<link rel="stylesheet" href="/assets/site.css?v={surum('site.css')}">
<script>try{{if(!sessionStorage.getItem('dm-intro')&&!matchMedia('(prefers-reduced-motion: reduce)').matches)document.documentElement.classList.add('intro')}}catch(e){{}}</script>
<script src="/assets/site.js?v={surum('site.js')}" defer></script>
<script type="application/ld+json" id="ld">
{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<a class="skip" href="#sayfa">{m['atla']}</a>
<div class="intro-ov" role="dialog" aria-label="Dimart Mimarlık">
  <div class="intro-in">
    <img class="intro-logo" src="/assets/dimart-yazi-beyaz.svg" alt="" width="280" height="37">
    <i class="intro-line"></i>
    {slogan_img(m, 360 / 520, "intro-slogan")}
    <p class="intro-gir"><button type="button" class="intro-ses"><span class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i></span>{m['muzikle']}</button><button type="button" class="intro-sessiz">{m['sessiz']}</button></p>
  </div>
</div>
""" + shell(path) + f"""
<main id="sayfa" data-page="{page}">
"""


MENU = [("/studyo/", "Stüdyo", "Yaklaşım ve ekip", "ic-mimarlik"),
        ("/hizmetler/", "Hizmetler", "Tasarım, inşaat, tadilat, fuar standı", "eskiz"),
        ("/projeler/", "Projeler", "Seçili işler", "insaat-anahtar-teslim"),
        ("/blog/", "Blog", "Rehberler ve notlar", "proje-ve-ruhsat"),
        ("/cizim-masasi/", "Çizim masası", "Planınızı çizin", "eskiz"),
        ("/iletisim/", "İletişim", "Projenizi konuşalım", "mimari-tasarim")]
MENU_EN = [("/en/studio/", "Studio", "Approach and team", "ic-mimarlik"),
           ("/en/services/", "Services", "From design to turnkey", "eskiz"),
           ("/en/projects/", "Projects", "Selected work", "insaat-anahtar-teslim"),
           ("/cizim-masasi/", "Drawing table", "Sketch your plan (Turkish)", "eskiz"),
           ("/en/contact/", "Contact", "Talk to us", "mimari-tasarim")]
MENU_NL = [("/nl/studio/", "Studio", "Aanpak en team", "ic-mimarlik"),
           ("/nl/diensten/", "Diensten", "Van ontwerp tot sleutelklaar", "eskiz"),
           ("/nl/projecten/", "Projecten", "Geselecteerd werk", "insaat-anahtar-teslim"),
           ("/cizim-masasi/", "Tekentafel", "Teken uw plattegrond (Turks)", "eskiz"),
           ("/nl/contact/", "Contact", "Laten we praten", "mimari-tasarim")]
MENULER = {"tr": MENU, "en": MENU_EN, "nl": MENU_NL}


def shell(path):
    cur = "/" + path
    f = FIRMA
    lang = dil_of(path)
    m = METIN[lang]
    menu = MENULER[lang]
    grup = es(path) or ESLER[0]
    diller = '<span aria-hidden="true">/</span>'.join(
        '<a aria-current="true">' + d.upper() + '</a>' if d == lang else
        f'<a href="/{grup[d]}" data-dil="{d}" hreflang="{d}" lang="{d}">{d.upper()}</a>' for d in DILLER)
    items = "\n".join(
        f'''      <li><a href="{href}" data-i="{i}"{' aria-current="page"' if cur.startswith(href) else ''}><span class="n">0{i + 1}</span><span class="t">{name}</span><small>{sub}</small></a></li>'''
        for i, (href, name, sub, _) in enumerate(menu))
    previews = "\n".join(frame(cz, f"pv pv{i}", decor=True, lang=lang) for i, (*_, cz) in enumerate(menu))
    return f"""<header class="top" id="top">
  <a class="brand" href="/{ESLER[0][lang]}" aria-label="{m['ana']}"><img src="/assets/dimart-yazi-beyaz.svg" alt="Dimart Mimarlık" width="128" height="17"></a>
  <p class="top-loc" aria-hidden="true">{m['il']}</p>
  <div class="util" role="group" aria-label="{m['util']}">
    <a href="/cizim-masasi/" id="masa-link" title="{m['masa_t']}">{m['masa']}</a>
    <button type="button" id="ses-btn" aria-pressed="false" aria-label="{m['muzik']}" title="{m['muzik_t']}"><span class="eq" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="ses-t" aria-hidden="true"><span>{m['acik']}</span><span>{m['kapali']}</span></span></button>
  </div>
  <a class="go top-cta" href="{m['iletisim']}">{m['cta']}</a>
  <p class="dil" aria-label="Dil / Language / Taal">{diller}</p>
  <button class="menu-btn" id="menu-btn" aria-expanded="false" aria-controls="nav"><span class="mb-t"><span>{m['menu']}</span><span>{m['kapat']}</span></span><span class="mb-i" aria-hidden="true"><i></i><i></i></span></button>
  <i class="top-bar" aria-hidden="true"></i>
</header>
<nav class="nav" id="nav" aria-label="{m['anamenu']}">
  <ol class="nav-list">
{items}
  </ol>
  <div class="nav-pv" aria-hidden="true">
{previews}
  </div>
  <div class="nav-foot">
    <a href="tel:{f['tel_link']}">{f['tel']}</a>
    <a href="tel:{NL['tel_link']}">{NL['tel']}</a>
    <a href="mailto:{f['eposta']}">{f['eposta']}</a>
    <a href="{INSTAGRAM}" rel="noopener me" target="_blank">Instagram</a>
    <span>{m['il']}</span>
    {slogan_img(m, 170 / 520)}
  </div>
</nav>"""


def harita_linkleri(m):
    return " · ".join(f'<a href="{u}" rel="noopener" target="_blank">{n}</a>' for n, u in m["harita_ac"])


def slogan_img(m, olcek, cls="slogan"):
    # el yazısı slogan her dilde kendi çevirisiyle; TR görselin ölçeğinde gösterilir
    src, w, h = m["slogan"]
    return f'<img class="{cls}" src="{src}" alt="" width="{round(w * olcek)}" height="{round(h * olcek)}" style="width:{round(w * olcek)}px">'


def footer(lang="tr"):
    f = FIRMA
    m = METIN[lang]
    menu = MENULER[lang]
    return f"""<footer class="foot">
  <div class="foot-cta" data-r>
    <p class="label">{m['f_il']}</p>
    <p class="foot-big"><a href="{m['iletisim']}">{m['f_big']}</a></p>
  </div>
  <dl class="meta foot-nap">
    <div><dt>{m['tel']}</dt><dd><a href="tel:{f['tel_link']}">{f['tel']}</a><br><a href="tel:{NL['tel_link']}">{NL['tel']}</a></dd></div>
    <div><dt>{m['eposta']}</dt><dd><a href="mailto:{f['eposta']}">{f['eposta']}</a></dd></div>
    <div><dt>{m['ofis']}</dt><dd>{m['il']}</dd></div>
    <div><dt>{m['harita']}</dt><dd>{harita_linkleri(m)}</dd></div>
    <div><dt>instagram</dt><dd><a href="{INSTAGRAM}" rel="noopener me" target="_blank">@dimart.mimarlik</a></dd></div>
  </dl>
  <nav class="foot-nav" aria-label="{m['altmenu']}">{"".join(f'<a href="{h}">{n}</a>' for h, n, *_ in menu)}{'<a href="/bolgeler/">Hizmet bölgeleri</a>' if lang == "tr" else ""}</nav>
  <div class="legal">
    <span>© 2026 {f['unvan']}</span>
    <span>{m['disiplin']} · {m['il']}</span>
    <span><a href="{m['gizlilik'][0]}">{m['gizlilik'][1]}</a></span>
    <span>{m['muzik_k']}: Erik Satie, <i>Gymnopédies</i> · {m['yorum']} <a href="https://archive.org/details/satie-gnossienne-gymnopedie" rel="noopener" target="_blank">Gregory Tait</a> · <a href="https://creativecommons.org/licenses/by/4.0/{m['lisans']}" rel="noopener license" target="_blank">CC BY 4.0</a></span>
  </div>
</footer>
</main>
</body>
</html>
"""


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": f"{SITE}/{p}"} for i, (n, p) in enumerate(items)]}


def faq_ld(qs):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}


def faq_html(qs):
    return "\n".join(f"      <details data-r><summary>{q}</summary><p>{a}</p></details>" for q, a in qs)


def words(text):
    """Cümleyi kelime kelime beliren span'lere böler (metin aynen HTML'de kalır)."""
    return " ".join(f'<span class="w" style="--i:{i}">{w}</span>' for i, w in enumerate(text.split()))


CIZIMLER_EN = {
    "mimari-tasarim": ("Front elevation · 1:100", "Elevation drawing of a two-storey house"),
    "ic-mimarlik": ("Interior · perspective", "Perspective drawing of a calm interior with an arched opening"),
    "proje-ve-ruhsat": ("Ground floor plan · 1:50", "Ground floor plan drawing of a house"),
    "insaat-anahtar-teslim": ("Section A-A · 1:100", "Building section showing slabs, columns and a staircase"),
    "eskiz": ("Sketch · axonometric", "Axonometric sketch of a house with a cantilevered upper floor"),
    "fuar-standi": ("Stand elevation · 1:50", "Elevation drawing of a double-deck exhibition stand with an upper floor and reception counter"),
}


CIZIMLER_NL = {
    "mimari-tasarim": ("Voorgevel · 1:100", "Geveltekening van een woning met twee bouwlagen"),
    "ic-mimarlik": ("Interieur · perspectief", "Perspectieftekening van een rustig interieur met een boogopening"),
    "proje-ve-ruhsat": ("Plattegrond begane grond · 1:50", "Plattegrond van de begane grond van een woning"),
    "insaat-anahtar-teslim": ("Doorsnede A-A · 1:100", "Doorsnede met vloeren, kolommen en een trap"),
    "eskiz": ("Schets · axonometrie", "Axonometrische schets van een woning met een uitkragende verdieping"),
    "fuar-standi": ("Standaanzicht · 1:50", "Aanzicht van een dubbeldeks beursstand met bovenverdieping en balie"),
}


def frame(slug, cls="", speed=None, decor=False, lang="tr"):
    mat, cap, alt, svg, vb = CIZIMLER[slug]
    if lang != "tr":
        cap, alt = (CIZIMLER_EN if lang == "en" else CIZIMLER_NL)[slug]
    sp = f' data-speed="{speed}"' if speed else ""
    a11y = 'aria-hidden="true"' if decor else f'role="img" aria-label="{alt}"'
    return f"""<figure class="frame m-{mat} {cls}"{sp}{'' if decor else ' data-r'}>
        <svg viewBox="{vb}" {a11y}>{svg}
        </svg>
        <figcaption>{cap}</figcaption>
      </figure>"""


def crumbs(name, lang="tr"):
    m = METIN[lang]
    ana = "/" + ESLER[0][lang]
    return f'<nav class="crumbs" aria-label="{m["konum"]}"><a href="{ana}">{m["anasayfa"]}</a><span>/</span><span>{name}</span></nav>'


def page_home():
    ld = [ORG, {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": "Dimart Mimarlık",
                "inLanguage": "tr-TR", "publisher": {"@id": f"{SITE}/#firma"}}, faq_ld(SSS)]
    pieces = "\n".join(f"""    <a class="piece p{i + 1}" href="/hizmetler/#{slug}" data-cursor="İncele">
      {frame(slug, speed=("0.08" if i % 2 else "-0.05"))}
      <div class="cap" data-r><h3>{kucuk(ad)}</h3><small>{kisa}</small></div>
    </a>""" for i, (code, ad, slug, kisa, *_) in enumerate(HIZMETLER))
    steps = "\n".join(f'      <li data-r style="--d:{i}"><span class="n">0{i + 1}</span><h3>{a}</h3><p>{b}</p></li>'
                      for i, (a, b) in enumerate(SUREC))
    return head("Dimart Mimarlık | İstanbul Mimarlık, İç Mimarlık ve İnşaat",
                "İstanbul'da mimarlık ve müteahhitlik: mimari tasarım, iç mimarlık, villa ve konut inşaatı, tadilat ve renovasyon, proje ve ruhsat, anahtar teslim uygulama. Dimart'ta hepsi tek ekipten.",
                "", ld, "home") + f"""  <section class="hero">
    {frame("eskiz", "hero-frame", "0.06")}
    <div class="hero-text" data-r>
      <p class="label">Mimarlık &amp; müteahhitlik · Türkiye · Hollanda</p>
      <h1>Tasarımdan anahtar teslime <span class="y">tek çizgi.</span></h1>
      <p class="lead">Dimart, İstanbul ve Hollanda'daki (Meerlo) ekipleriyle villa, konut, ofis ve ticari mekânları tasarlar, projelendirir ve inşa eder. Çizimi yapan ekip şantiyeyi de yönetir; siz tek muhatapla çalışırsınız.</p>
      <p class="links"><a class="go" href="/iletisim/">Projenizi konuşalım</a><a class="go" href="/hizmetler/">Hizmetler</a></p>
    </div>
    <p class="cue" aria-hidden="true">kaydırın</p>
  </section>

  <section class="works" aria-labelledby="calismalar">
    <h2 class="label" id="calismalar" data-r>Hizmetler · çizimden yapıya</h2>
{pieces}
  </section>

{vitrin_html("tr")}
  <section class="say" aria-labelledby="yaklasim">
    <h2 class="label" id="yaklasim" data-r>Yaklaşım</h2>
    <p class="statement" data-r>{words("Her yapı bir çizgiyle başlar. Biz o çizgiyi ilk eskizden son anahtara kadar elden bırakmıyoruz.")}</p>
    <dl class="meta facts" data-r>
      <div><dt>disiplin</dt><dd>Mimarlık, iç mimarlık, inşaat</dd></div>
      <div><dt>model</dt><dd>Tek ekip, tek sözleşme</dd></div>
      <div><dt>yapılar</dt><dd>Villa, konut, ofis, ticari mekân</dd></div>
      <div><dt>ofisler</dt><dd>Türkiye · Hollanda</dd></div>
    </dl>
  </section>

  <section class="process" aria-labelledby="surec">
    <div class="sec-head" data-r><h2 class="label" id="surec">Süreç</h2><p class="h">Beş adımda teslim</p></div>
    <ol class="steps">
      <i class="steps-line" aria-hidden="true"></i>
{steps}
    </ol>
  </section>

  <section class="blog-list home-blog" aria-labelledby="notlar">
    <div class="sec-head" data-r><h2 class="label" id="notlar">Blog</h2><p class="h">Karar vermeden önce okuyun</p></div>
    <ol>
{yazi_listesi(YAZILAR[:3])}
    </ol>
    <p class="links" data-r><a class="go" href="/blog/">Tüm yazılar</a></p>
  </section>

  <section class="qa" aria-labelledby="sss">
    <div class="sec-head" data-r><h2 class="label" id="sss">Sık sorulan sorular</h2><p class="h">Merak edilenler</p></div>
    <div class="faq">
{faq_html(SSS)}
    </div>
  </section>
""" + footer()


def page_studyo():
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Stüdyo", "studyo/")]),
          {"@type": "AboutPage", "url": f"{SITE}/studyo/", "about": {"@id": f"{SITE}/#firma"}}]
    f = FIRMA
    return head("Stüdyo: İstanbul'da mimarlık ve müteahhitlik firması | Dimart Mimarlık",
                "Dimart Mimarlık ve Müteahhitlik A.Ş. hakkında: tasarım, proje, ruhsat ve inşaatı tek ekipte birleştiren İstanbul merkezli mimarlık ofisi. Yaklaşımımız ve çalışma biçimimiz.",
                "studyo/", ld, "studyo") + f"""  <section class="page-hero">
    {crumbs("Stüdyo")}
    <h1 data-r>Çizen de, <span class="y">inşa eden de biziz.</span></h1>
    <p class="lead" data-r>Dimart Mimarlık ve Müteahhitlik, mimari tasarım, iç mimarlık ve inşaatı tek ekipte birleştiren, İstanbul merkezli ve Hollanda'nın Meerlo kentinde de ofisi bulunan bir mimarlık ve müteahhitlik stüdyosudur.</p>
  </section>
  <section class="split">
    {frame("ic-mimarlik", "", "0.05")}
    <div class="prose" data-r>
      <p class="statement sm">{words("İyi bir mekân, kâğıttaki çizgi ile şantiyedeki duvar aynı elden çıktığında olur.")}</p>
      <p>Birçok projede tasarım bir ofiste, uygulama başka bir firmada yapılır. Aradaki boşlukta detaylar kaybolur, maliyetler sapar, karar verme yükü size kalır.</p>
      <p>Biz bu boşluğu kapatmak için kurulduk. <strong>Tasarım, proje, ruhsat ve inşaatı aynı ekiple yürütüyoruz.</strong> Çizdiğimiz her detayın sahada nasıl yapılacağını bilerek çiziyor, sahada karşılaştığımız her durumu tasarımın diliyle çözüyoruz.</p>
      <p>Sıcak, sade ve uzun ömürlü mekânlar seviyoruz: doğru oranlar, dürüst malzemeler, iyi ışık.</p>
    </div>
  </section>
  <section class="split rev" aria-labelledby="bolge">
    <div data-r><h2 class="label" id="bolge">Çalışma biçimi</h2><p class="h">Ofiste çizer, sahada yaparız</p></div>
    <dl class="meta reg" data-r>
      <div><dt>İstanbul ofisi</dt><dd>{f['adres']}, {f['pk']} {f['ilce']} / {f['il']}</dd></div>
      <div><dt>Hollanda ofisi</dt><dd>{NL['adres']}, {NL['pk']} {NL['il']}, Hollanda</dd></div>
      <div><dt>yapı türleri</dt><dd>Villa, müstakil ev, konut, ofis, ticari ve turizm yapıları</dd></div>
      <div><dt>çalışma biçimi</dt><dd>Keşif ve şantiye yönetimi yerinde, tasarım ve koordinasyon İstanbul ve Meerlo ofislerinde</dd></div>
    </dl>
  </section>
""" + footer()


DETAY = {"insaat-anahtar-teslim": "anahtar-teslim-insaat"}
# Hizmetler sayfasında ana dört hizmetin ardından gelen bloklar (ana sayfa düzeni dört hizmetle kalır)
EK_HIZMETLER = [
    ("TAD", "Tadilat ve renovasyon", "tadilat-renovasyon",
     "Komple daire yenileme, banyo ve mutfak tadilatı, tesisat ve elektrik.",
     "Tadilatı önce çizer, malzemeyi söküme başlamadan seçer ve sipariş ederiz. Eski binalarda tesisatı, elektriği ve su yalıtımını kaplamalardan önce yeniler; işi kalem kalem yazılı bir takvimle, kendi ekibimizle anahtar teslim yaparız.",
     ["Komple daire yenileme", "Banyo tadilatı", "Mutfak yenileme", "Tesisat ve elektrik", "Zemin, duvar ve tavan", "Kapı ve doğrama"], "ic-mimarlik"),
    ("FUA", "Fuar standı", "fuar-standi",
     "Ahşap, modüler ve çift katlı fuar standı tasarımı ve yapımı.",
     "Fuar standını bir yapı gibi ele alırız: plan, cephe, ışık ve malzeme. Tasarımı yapan ekip standı atölyede hazırlar, fuar alanında kurar ve fuar bitince söker. Eylül–Aralık 2026 arasında Türkiye ve Avrupa'daki fuarlarda toplam 1.625 m² stant kurduk: Avrupa'da 1.300 m², İstanbul'da 325 m².",
     ["Stant tasarımı ve 3B", "Çift katlı stant", "Ahşap ve modüler üretim", "Grafik ve baskı", "Aydınlatma", "Kurulum ve söküm"], "fuar-standi"),
]


def page_hizmetler():
    tum = [h + (h[2],) for h in HIZMETLER] + EK_HIZMETLER
    svc_ld = [{"@type": "Service", "@id": f"{SITE}/hizmetler/#{slug}", "name": ad, "description": uzun,
               "provider": {"@id": f"{SITE}/#firma"}, "areaServed": {"@type": "Country", "name": "Türkiye"}}
              for code, ad, slug, kisa, uzun, _, _ in tum]
    katalog = {"@type": "OfferCatalog", "@id": f"{SITE}/hizmetler/#alanlar", "name": "Uzmanlık alanları",
              "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "description": b,
                                   "provider": {"@id": f"{SITE}/#firma"}}} for a, b in ALANLAR]}
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Hizmetler", "hizmetler/")])] + svc_ld + [katalog, faq_ld(SSS[:7])]
    alanlar = "\n".join(f'      <li data-r style="--d:{i % 3}"><span class="n">{i + 1:02d}</span><h3>{a}</h3><p>{b}</p></li>'
                        for i, (a, b) in enumerate(ALANLAR))
    blocks = "\n".join(f"""  <article class="svc{' rev' if i % 2 else ''}" id="{slug}">
    <div class="svc-text" data-r>
      <p class="label">{i + 1:02d} / {len(tum):02d}</p>
      <h2>{ad}</h2>
      <p>{uzun}</p>
      <dl class="meta">
        <div><dt>kapsam</dt><dd>{' · '.join(items)}</dd></div>
      </dl>
      <p class="links"><a class="go" href="/hizmetler/{DETAY.get(slug, slug)}/">{ad} ayrıntıları</a></p>
    </div>
    {frame(cz, "", "0.06")}
  </article>""" for i, (code, ad, slug, kisa, uzun, items, cz) in enumerate(tum))
    return head("Hizmetler: mimari tasarım, iç mimarlık, ruhsat ve anahtar teslim inşaat | Dimart Mimarlık",
                "Dimart Mimarlık hizmetleri: mimari tasarım, iç mimarlık, ev ve daire tadilatı, proje ve ruhsat, anahtar teslim villa ve konut inşaatı, fuar standı tasarımı ve yapımı.",
                "hizmetler/", ld, "hizmetler") + f"""  <section class="page-hero">
    {crumbs("Hizmetler")}
    <h1 data-r>Bir çizgiden <span class="y">bitmiş yapıya.</span></h1>
    <p class="lead" data-r>İstanbul merkezli ekibimizle mimari tasarım, iç mimarlık, proje ve ruhsat, inşaat ve anahtar teslim uygulama, tadilat ve fuar standı. İhtiyacınız olan aşamayı ya da tüm süreci üstleniyoruz.</p>
  </section>
{blocks}
  <section class="areas" aria-labelledby="alanlar">
    <div class="sec-head" data-r><h2 class="label" id="alanlar">Uzmanlık alanları</h2><p class="h">En çok yaptığımız işler</p></div>
    <ol>
{alanlar}
    </ol>
  </section>
  <section class="qa" aria-labelledby="sss">
    <div class="sec-head" data-r><h2 class="label" id="sss">Sık sorulan sorular</h2><p class="h">Merak edilenler</p></div>
    <div class="faq">
{faq_html(SSS[:7])}
    </div>
  </section>
  <section class="split rev" aria-labelledby="bolgeler">
    <div data-r><h2 class="label" id="bolgeler">Hizmet bölgeleri</h2><p class="h">Anadolu Yakası'nda yakınınızdayız</p></div>
    <div class="prose" data-r>
      <p>Ofisimiz Sancaktepe'de. {", ".join(f'<a href="/bolgeler/{b["slug"]}/">{b["ad"]}</a>' for b in BOLGELER)} başta olmak üzere Anadolu Yakası'nın tüm ilçelerinde çalışıyoruz.</p>
      <p class="links"><a class="go" href="/bolgeler/">Tüm bölgeler</a></p>
    </div>
  </section>
""" + footer()


HIZMET_M = {
    "tr": {"ana": "Ana sayfa", "hiz": "Hizmetler", "kisaca": "Kısaca", "ne": "Neler yapıyoruz", "ne_h": "Hizmetin kapsamı",
           "surec": "Süreç", "surec_h": "Adım adım", "fiyat": "Fiyatı ne belirler?", "fiyat_h": "Teklifi etkileyen kalemler",
           "fiyat_p": "Keşiften sonra iş kalemlerini, malzemeyi ve süreyi ayrı ayrı yazan bir teklif hazırlıyoruz. Teklifi en çok şunlar etkiler:",
           "proje": "Projelerden", "proje_h": "Bu hizmetle yaptıklarımız", "tum": "Tüm projeler", "yazi": "Okumak isteyebilirsiniz", "sss": "Sık sorulan sorular",
           "sss_h": "Merak edilenler", "cta_l": "Projenizi konuşalım", "cta_h": "Önce yerinde görelim",
           "cta_p": "Arayın ya da yazın; ihtiyacınızı ve bütçenizi dinleyip size kapsam ve takvim önerelim.", "ara": "Hemen arayın", "il": "İletişim",
           "diger": "Diğer hizmetler", "git": "Projeye git"},
    "en": {"ana": "Home", "hiz": "Services", "kisaca": "In short", "ne": "What we do", "ne_h": "Scope of the service",
           "surec": "Process", "surec_h": "Step by step", "fiyat": "What sets the price?", "fiyat_h": "What affects the proposal",
           "fiyat_p": "After a visit we send a proposal listing work items, materials and time separately. The main factors:",
           "proje": "From our projects", "proje_h": "Work in this field", "tum": "All projects", "yazi": "Further reading", "sss": "Frequently asked questions",
           "sss_h": "Good to know", "cta_l": "Talk to us", "cta_h": "Let us see it first",
           "cta_p": "Call or write; we listen to your needs and budget and propose a scope and schedule.", "ara": "Call now", "il": "Contact",
           "diger": "Other services", "git": "View project"},
    "nl": {"ana": "Home", "hiz": "Diensten", "kisaca": "In het kort", "ne": "Wat we doen", "ne_h": "Omvang van de dienst",
           "surec": "Werkwijze", "surec_h": "Stap voor stap", "fiyat": "Wat bepaalt de prijs?", "fiyat_h": "Wat de offerte beïnvloedt",
           "fiyat_p": "Na een bezoek ontvangt u een offerte met werkzaamheden, materialen en tijd apart vermeld. De belangrijkste factoren:",
           "proje": "Uit onze projecten", "proje_h": "Werk op dit gebied", "tum": "Alle projecten", "yazi": "Verder lezen", "sss": "Veelgestelde vragen",
           "sss_h": "Goed om te weten", "cta_l": "Laten we praten", "cta_h": "Eerst ter plaatse kijken",
           "cta_p": "Bel of mail; we luisteren naar uw wensen en budget en stellen een aanpak en planning voor.", "ara": "Bel direct", "il": "Contact",
           "diger": "Andere diensten", "git": "Bekijk project"},
}


def hizmet_metin(h, lang):
    """Sayfanın o dildeki alanları (TR ana sözlük, EN/NL alt sözlükler)."""
    return h if lang == "tr" else {**h, **h[lang]}


HL_M = {"tr": ("Hizmet sayfaları", "Her hizmet ayrıntılı"), "en": ("Service pages", "In detail"), "nl": ("Dienstpagina's", "In detail")}


def hizmet_sayfa_listesi(lang="tr"):
    hs = [x for x in HIZMET_SAYFALARI if lang == "tr" or lang in x]
    lis = "\n".join(f'''      <li data-r style="--d:{k % 3}"><a href="/{HIZMET_YOL[lang]}{hizmet_metin(x, lang)['slug']}/"><span class="n">{k + 1:02d}</span><h3>{hizmet_metin(x, lang)['ad']}</h3><p>{hizmet_metin(x, lang)['lead'].split('. ')[0]}.</p></a></li>'''
                    for k, x in enumerate(hs))
    a, b = HL_M[lang]
    return f"""  <section class="areas bolge-liste" aria-labelledby="hsayfa">
    <div class="sec-head" data-r><h2 class="label" id="hsayfa">{a}</h2><p class="h">{b}</p></div>
    <ol>
{lis}
    </ol>
  </section>
"""


def page_hizmet(h0, lang="tr"):
    h = hizmet_metin(h0, lang)
    hm = HIZMET_M[lang]
    i = DIL_I[lang]
    yol = f"{HIZMET_YOL[lang]}{h['slug']}/"
    url = f"{SITE}/{yol}"
    ana = ESLER[0][lang]
    ld = [ORG, crumbs_ld([(hm["ana"], ana), (hm["hiz"], HIZMET_YOL[lang]), (h["ad"], yol)]),
          {"@type": "Service", "@id": f"{url}#hizmet", "name": h["ad"], "serviceType": h["ad"], "description": h["ozet"],
           "url": url, "provider": {"@id": f"{SITE}/#firma"}, "areaServed": ORG["areaServed"],
           "hasOfferCatalog": {"@type": "OfferCatalog", "name": h["ad"], "itemListElement": [
               {"@type": "Offer", "itemOffered": {"@type": "Service", "name": a, "description": b}} for a, b in h["isler"]]}},
          faq_ld(h["sss"])]
    meta = "\n".join(f"      <div><dt>{a}</dt><dd>{b}</dd></div>" for a, b in h["meta"])
    giris = "\n".join(f"      <p>{p}</p>" for p in h["giris"])
    isler = "\n".join(f'      <li data-r style="--d:{k % 2}"><span class="n">{k + 1:02d}</span><h3>{a}</h3><p>{t}</p></li>'
                      for k, (a, t) in enumerate(h["isler"]))
    surec = "\n".join(f'      <li data-r style="--d:{k % 2}"><span class="n">{k + 1:02d}</span><h3>{a}</h3><p>{t}</p></li>'
                      for k, (a, t) in enumerate(h["surec"]))
    fiyat = "".join(f"<li>{x}</li>" for x in h["fiyat"])
    proj = {p["slug"]: p for p in PROJE_FOTO}
    if h["proje"]:
        figs = []
        for j, (ps, fa) in enumerate(h["proje"][:3]):
            p = proj[ps]
            f = next(x for x in p["fotolar"] if x["ad"] == fa)
            figs.append(f"""      <a class="ph g{j}" href="/{PROJE_YOL[lang]}{ps}/" data-cursor="{hm['git']}">
        <div class="frame" data-r>{foto_img(p, f, lang, "(max-width: 860px) 80vw, 30vw")}</div>
        <span class="ph-cap">{f['cap'][i]} · {p['ad'][i]}, {p['yer'][i]}</span>
      </a>""")
        gorsel = f"""  <section class="proj bolge-proj" aria-labelledby="hproje">
    <div class="sec-head" data-r><h2 class="label" id="hproje">{hm['proje']}</h2><p class="h">{hm['proje_h']}</p></div>
    <div class="proj-g">
{chr(10).join(figs)}
    </div>
    <p class="links" data-r><a class="go" href="/{PROJE_YOL[lang]}">{hm['tum']}</a></p>
  </section>
"""
    else:
        gorsel = f"""  <section class="svc">
    <div class="svc-text" data-r><p class="label">{h['meta'][-1][0]}</p><p>{h['meta'][-1][1]}</p></div>
    {frame(h['cizim'], "", "0.06", lang=lang)}
  </section>
"""
    yazilar = ""
    if lang == "tr" and h.get("yazilar"):
        ys = [y for s in h["yazilar"] for y in YAZILAR if y["slug"] == s]
        yazilar = f"""  <section class="blog-list more" aria-labelledby="hyazi">
    <h2 class="label" id="hyazi" data-r>{hm['yazi']}</h2>
    <ol>
{yazi_listesi(ys)}
    </ol>
  </section>
"""
    digerleri = [x for x in HIZMET_SAYFALARI if x["slug"] != h["slug"] and (lang == "tr" or lang in x)]
    diger = " · ".join(f'<a href="/{HIZMET_YOL[lang]}{hizmet_metin(x, lang)["slug"]}/">{hizmet_metin(x, lang)["ad"]}</a>' for x in digerleri)
    tel = FIRMA if lang != "nl" else NL
    return head(f"{h['title']} | Dimart", h["desc"], yol, ld, "hizmet") + f"""  <section class="page-hero">
    <nav class="crumbs" aria-label="{METIN[lang]['konum']}"><a href="/{ana}">{hm['ana']}</a><span>/</span><a href="/{HIZMET_YOL[lang]}">{hm['hiz']}</a><span>/</span><span>{h['ad']}</span></nav>
    <h1 data-r>{h['h1']}</h1>
    <p class="lead" data-r>{h['lead']}</p>
  </section>
  <section class="split">
    <dl class="meta reg" data-r>
{meta}
    </dl>
    <div class="prose" data-r>
      <aside class="kisaca"><p class="label">{hm['kisaca']}</p><p>{h['ozet']}</p></aside>
{giris}
    </div>
  </section>
  <section class="areas" aria-labelledby="hne">
    <div class="sec-head" data-r><h2 class="label" id="hne">{hm['ne']}</h2><p class="h">{hm['ne_h']}</p></div>
    <ol>
{isler}
    </ol>
  </section>
{gorsel}  <section class="areas" aria-labelledby="hsurec">
    <div class="sec-head" data-r><h2 class="label" id="hsurec">{hm['surec']}</h2><p class="h">{hm['surec_h']}</p></div>
    <ol>
{surec}
    </ol>
  </section>
  <section class="split rev" aria-labelledby="hfiyat">
    <div data-r><h2 class="label" id="hfiyat">{hm['fiyat']}</h2><p class="h">{hm['fiyat_h']}</p></div>
    <div class="prose" data-r>
      <p>{hm['fiyat_p']}</p>
      <ul>{fiyat}</ul>
    </div>
  </section>
{yazilar}  <section class="qa" aria-labelledby="hsss">
    <div class="sec-head" data-r><h2 class="label" id="hsss">{hm['sss']}</h2><p class="h">{hm['sss_h']}</p></div>
    <div class="faq">
{faq_html(h['sss'])}
    </div>
  </section>
  <section class="split rev">
    <div data-r><h2 class="label">{hm['cta_l']}</h2><p class="h">{hm['cta_h']}</p></div>
    <div class="prose" data-r>
      <p>{hm['cta_p']}</p>
      <p class="links"><a class="go" href="tel:{tel['tel_link']}">{hm['ara']}</a><a class="go" href="{METIN[lang]['iletisim']}">{hm['il']}</a></p>
      <p class="bolge-komsu"><span class="label">{hm['diger']}</span><br>{diger}</p>
    </div>
  </section>
""" + footer(lang)


DIL_I = {"tr": 0, "en": 1, "nl": 2}
PROJE_YOL = {"tr": "projeler/", "en": "en/projects/", "nl": "nl/projecten/"}
PROJE_M = {
    "tr": {"buyut": "Büyüt", "yer": "konum", "yil": "yıl", "kapsam": "kapsam", "foto": "görsel", "dizin": "Projeler dizini",
           "ana": "Ana sayfa", "projeler": "Projeler", "ac": "Projeyi açın", "sonraki": "Sonraki proje", "tum": "Tüm projeler",
           "cta_l": "Benzer bir proje mi?", "cta_h": "Sizin için de çizelim",
           "cta_p": "Evinizi ya da iş yerinizi yerinde görelim, ihtiyacınızı dinleyelim; size kapsam ve takvim önerelim.",
           "cta": "Projenizi konuşalım", "bolge": "Bu ilçede çalışıyoruz", "hizmet": "İç mimarlık hizmeti"},
    "en": {"buyut": "View", "yer": "location", "yil": "year", "kapsam": "scope", "foto": "images", "dizin": "Project index",
           "ana": "Home", "projeler": "Projects", "ac": "Open project", "sonraki": "Next project", "tum": "All projects",
           "cta_l": "A similar project?", "cta_h": "Let us draw yours",
           "cta_p": "We visit your home or workplace, listen to what you need and propose a scope and schedule.",
           "cta": "Talk to us", "bolge": None, "hizmet": "Interior design service"},
    "nl": {"buyut": "Bekijk", "yer": "locatie", "yil": "jaar", "kapsam": "opdracht", "foto": "beelden", "dizin": "Projectoverzicht",
           "ana": "Home", "projeler": "Projecten", "ac": "Project openen", "sonraki": "Volgend project", "tum": "Alle projecten",
           "cta_l": "Een vergelijkbaar project?", "cta_h": "Wij tekenen het uwe",
           "cta_p": "We bekijken uw woning of werkplek, luisteren naar uw wensen en stellen een aanpak en planning voor.",
           "cta": "Laten we praten", "bolge": None, "hizmet": "Interieurontwerp"},
}


def foto_boyut(slug, ad):
    """Üretilmiş webp dosyalarından (genişlik, dosya yolu, gerçek en, boy) listesi."""
    from PIL import Image
    out = []
    for w in GENISLIKLER:
        f = ROOT / "assets" / "projeler" / slug / f"{ad}-{w}.webp"
        if f.exists():
            with Image.open(f) as im:
                out.append((f"/assets/projeler/{slug}/{f.name}", im.width, im.height))
    return out


def foto_img(p, f, lang, sizes):
    boy = foto_boyut(p["slug"], f["ad"])
    src, w, h = boy[0]
    srcset = ", ".join(f"{s} {ww}w" for s, ww, _ in boy)
    return f'<img src="{src}" srcset="{srcset}" sizes="{sizes}" width="{w}" height="{h}" alt="{esc_attr(f["alt"][DIL_I[lang]])}" loading="lazy" decoding="async">'


VITRIN_M = {"tr": ("Seçili projeler", "Tüm projeler", "Projeye git"),
            "en": ("Selected projects", "All projects", "View project"),
            "nl": ("Geselecteerde projecten", "Alle projecten", "Bekijk project")}


def vitrin_html(lang):
    i = DIL_I[lang]
    bas, tum, git = VITRIN_M[lang]
    proj = {p["slug"]: p for p in PROJE_FOTO}
    parca = []
    for k, (ps, fa) in enumerate(VITRIN):
        p = proj[ps]
        f = next(x for x in p["fotolar"] if x["ad"] == fa)
        parca.append(f"""    <a class="piece p{k + 1}" href="/{PROJE_YOL[lang]}{ps}/" data-cursor="{git}">
      <div class="frame ph-v" data-r data-speed="{'0.08' if k % 2 else '-0.05'}">{foto_img(p, f, lang, "(max-width: 860px) 80vw, 34vw")}</div>
      <div class="cap" data-r><h3>{kucuk(p['ad'][i], lang)}</h3><small>{f['cap'][i]} · {p['yer'][i]} · {p['yil']}</small></div>
    </a>""")
    return f"""  <section class="works vitrin" aria-labelledby="vitrin">
    <h2 class="label" id="vitrin" data-r>{bas}</h2>
{chr(10).join(parca)}
    <p class="links vitrin-son" data-r><a class="go" href="/{PROJE_YOL[lang]}">{tum}</a></p>
  </section>
"""


def bolge_proje_html(b):
    ps = [p for p in PROJE_FOTO if p.get("bolge") == b["slug"]]
    yakin = False
    if not ps and b.get("yakin"):
        ps = [p for p in PROJE_FOTO if p.get("bolge") == b["yakin"]]
        yakin = True
    if not ps:
        return ""
    p = ps[0]
    figs = "\n".join(f"""      <a class="ph g{j}" href="/projeler/{p['slug']}/" data-cursor="Projeye git">
        <div class="frame" data-r>{foto_img(p, f, "tr", "(max-width: 860px) 80vw, 30vw")}</div>
        <span class="ph-cap">{f['cap'][0]}</span>
      </a>""" for j, f in enumerate(p["fotolar"][:3]))
    return f"""  <section class="proj bolge-proj" aria-labelledby="bproje">
    <div class="sec-head" data-r><h2 class="label" id="bproje">{"Yakınımızdaki bir proje" if yakin else b['de'] + " bir projemiz"}</h2><p class="h">{p['ad'][0]} · {p['yer'][0] + " · " if yakin else ""}{p['yil']}</p></div>
    <div class="proj-g">
{figs}
    </div>
    <p class="links" data-r><a class="go" href="/projeler/{p['slug']}/">Projenin tüm fotoğrafları</a></p>
  </section>
"""


def galeri(p, lang):
    i = DIL_I[lang]
    pm = PROJE_M[lang]
    figs = []
    for j, f in enumerate(p["fotolar"]):
        boy = foto_boyut(p["slug"], f["ad"])
        src, w, h = boy[0]
        big, bw, bh = boy[-1]
        srcset = ", ".join(f"{s} {ww}w" for s, ww, _ in boy)
        sp = ' data-speed="0.05"' if j % 3 == 1 else (' data-speed="-0.03"' if j % 3 == 2 else "")
        yon = "yatay" if w > h * 1.1 else "dik"
        figs.append(f"""      <figure class="ph g{j % 6} {yon}"{sp}>
    <a class="lb" href="{big}" data-w="{bw}" data-h="{bh}" data-cursor="{pm['buyut']}">
      <div class="frame" data-r><img src="{src}" srcset="{srcset}" sizes="(max-width: 860px) 80vw, 40vw" width="{w}" height="{h}" alt="{esc_attr(f['alt'][i])}" loading="lazy" decoding="async"></div>
    </a>
    <figcaption>{f['cap'][i]}</figcaption>
      </figure>""")
    return chr(10).join(figs)


def proje_ld(lang, sadece=None):
    i = DIL_I[lang]
    url = f"{SITE}/{PROJE_YOL[lang]}"
    isler = []
    for p in PROJE_FOTO:
        if sadece and p["slug"] != sadece:
            continue
        imgs = []
        for f in p["fotolar"]:
            src, w, h = foto_boyut(p["slug"], f["ad"])[-1]
            imgs.append({"@type": "ImageObject", "contentUrl": SITE + src, "url": SITE + src, "width": w, "height": h,
                         "name": f"{p['ad'][i]}: {f['cap'][i]}", "caption": f["alt"][i], "inLanguage": lang,
                         "creditText": "Dimart Mimarlık", "creator": {"@id": f"{SITE}/#firma"},
                         "copyrightHolder": {"@id": f"{SITE}/#firma"}})
        isler.append({"@type": "CreativeWork", "@id": f"{url}{p['slug']}/#proje", "url": f"{url}{p['slug']}/",
                      "name": f"{p['ad'][i]} · {p['yer'][i]}", "description": p["not"][i], "genre": p["kapsam"][i], "inLanguage": lang,
                      **({"creativeWorkStatus": p["durum"][i]} if p.get("durum") else {"dateCreated": p["yil"][-4:]}),
                      "creator": {"@id": f"{SITE}/#firma"},
                      "locationCreated": {"@type": "Place", "name": p["yer"][i], "address": {
                          "@type": "PostalAddress", "addressLocality": p["yer"][i].split(",")[0], "addressRegion": p["il"],
                          "addressCountry": "TR"}},
                      "image": imgs})
    return isler


def page_proje(p, lang):
    i = DIL_I[lang]
    pm = PROJE_M[lang]
    yol = f"{PROJE_YOL[lang]}{p['slug']}/"
    ana = ESLER[0][lang]
    is_ = proje_ld(lang, p["slug"])[0]
    ld = [ORG, crumbs_ld([(pm["ana"], ana), (pm["projeler"], PROJE_YOL[lang]), (p["ad"][i], yol)]),
          {"@type": "WebPage", "url": f"{SITE}/{yol}", "name": p["ad"][i], "inLanguage": lang,
           "primaryImageOfPage": is_["image"][0], "mainEntity": {"@id": is_["@id"]}}, is_]
    k = PROJE_FOTO.index(p)
    snr = PROJE_FOTO[(k + 1) % len(PROJE_FOTO)]
    durum = f' · <span class="y">{p["durum"][i]}</span>' if p.get("durum") else ""
    bolge = ""
    if lang == "tr" and p.get("bolge"):
        bo = next(b for b in BOLGELER if b["slug"] == p["bolge"])
        bolge = f'<a class="go" href="/bolgeler/{bo["slug"]}/">{bo["ad"]} iç mimarlık ve tadilat</a>'
    hizmet = {"tr": "/hizmetler/#ic-mimarlik", "en": "/en/services/#ic-mimarlik", "nl": "/nl/diensten/#ic-mimarlik"}[lang]
    unvan = {"tr": f"{p['ad'][i]} | {p['yer'][i]} iç mimarlık projesi | Dimart Mimarlık",
             "en": f"{p['ad'][i]} | Interior design project in {p['yer'][i]} | Dimart Architecture",
             "nl": f"{p['ad'][i]} | Interieurproject in {p['yer'][i]} | Dimart Architectuur"}[lang]
    paras = "".join(f"<p>{t}</p>" for t in p["uzun"][i])
    return head(unvan, f"{p['yer'][i]}: {p['not'][i]}", yol, ld, "projeler") + f"""  <section class="page-hero short">
    <nav class="crumbs" aria-label="{METIN[lang]['konum']}"><a href="/{ana}">{pm['ana']}</a><span>/</span><a href="/{PROJE_YOL[lang]}">{pm['projeler']}</a><span>/</span><span>{p['ad'][i]}</span></nav>
    <h1 data-r>{p['ad'][i]}</h1>
    <p class="lead" data-r>{p['yer'][i]}</p>
  </section>
  <section class="split proj-detay">
    <dl class="meta reg" data-r>
      <div><dt>{pm['yer']}</dt><dd>{p['yer'][i]}</dd></div>
      <div><dt>{pm['yil']}</dt><dd>{p['yil']}{durum}</dd></div>
      <div><dt>{pm['kapsam']}</dt><dd>{p['kapsam'][i]}</dd></div>
      <div><dt>{pm['foto']}</dt><dd>{len(p['fotolar'])}</dd></div>
    </dl>
    <div class="prose" data-r>
      {paras}
      <p class="links"><a class="go" href="{hizmet}">{pm['hizmet']}</a>{bolge}</p>
    </div>
  </section>
  <article class="proj" aria-label="{p['ad'][i]}">
    <div class="proj-g">
{galeri(p, lang)}
    </div>
  </article>
  <nav class="proj-sonraki" aria-label="{pm['sonraki']}" data-r>
    <p class="label">{pm['sonraki']}</p>
    <a href="/{PROJE_YOL[lang]}{snr['slug']}/" data-cursor="{pm['ac']}"><span class="h">{snr['ad'][i]}</span><small>{snr['yer'][i]}</small></a>
    <p class="links"><a class="go" href="/{PROJE_YOL[lang]}">{pm['tum']}</a></p>
  </nav>
  <section class="split proj-son">
    <div data-r><p class="label">{pm['cta_l']}</p><p class="h">{pm['cta_h']}</p></div>
    <div class="prose" data-r>
      <p>{pm['cta_p']}</p>
      <p class="links"><a class="go" href="{METIN[lang]['iletisim']}">{pm['cta']}</a></p>
    </div>
  </section>
""" + footer(lang)


def proje_html(lang):
    i = DIL_I[lang]
    pm = PROJE_M[lang]
    dizin = "\n".join(f'      <li><a href="#{p["slug"]}"><span class="n">{k + 1:02d}</span>{p["ad"][i]}</a></li>'
                       for k, p in enumerate(PROJE_FOTO))
    bloklar = []
    for k, p in enumerate(PROJE_FOTO):
        figs = galeri(p, lang)
        bloklar.append(f"""  <article class="proj" id="{p['slug']}" aria-labelledby="{p['slug']}-b">
    <header class="proj-head" data-r>
      <span class="n">{k + 1:02d}</span>
      <h2 id="{p['slug']}-b"><a href="/{PROJE_YOL[lang]}{p['slug']}/">{p['ad'][i]}</a>{f' <small class="durum">{p["durum"][i]}</small>' if p.get('durum') else ''}</h2>
      <dl class="meta">
        <div><dt>{pm['yer']}</dt><dd>{p['yer'][i]}</dd></div>
        <div><dt>{pm['yil']}</dt><dd>{p['yil']}{f' · <span class="y">{p["durum"][i]}</span>' if p.get('durum') else ''}</dd></div>
        <div><dt>{pm['kapsam']}</dt><dd>{p['kapsam'][i]}</dd></div>
        <div><dt>{pm['foto']}</dt><dd>{len(p['fotolar'])}</dd></div>
      </dl>
      <p>{p['not'][i]}<br><a class="go" href="/{PROJE_YOL[lang]}{p['slug']}/">{pm['ac']}</a></p>
    </header>
    <div class="proj-g">
{figs}
    </div>
  </article>""")
    return f"""  <nav class="proj-idx" aria-label="{pm['dizin']}" data-r>
    <ol>
{dizin}
    </ol>
  </nav>
{chr(10).join(bloklar)}
"""


PROJE_OZET = "; ".join(f"{x['ad'][0]} ({x['yer'][0]}, {x.get('durum', [x['yil']])[0]})" for x in PROJE_FOTO)


def page_projeler():
    isler = proje_ld("tr")
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Projeler", "projeler/")]),
          {"@type": "CollectionPage", "url": f"{SITE}/projeler/", "name": "Projeler", "inLanguage": "tr",
           "about": {"@id": f"{SITE}/#firma"}, "primaryImageOfPage": isler[0]["image"][0],
           "hasPart": [{"@id": x["@id"]} for x in isler]}] + isler
    return head("Projeler: Kadıköy, Ataşehir, Tuzla ve Yalova'da iç mimarlık | Dimart Mimarlık",
                "Dimart Mimarlık'ın iç mimarlık projeleri: Kadıköy ve Ataşehir'de daireler, Tuzla'da kış bahçesi, Yalova Kazımiye'de yeşil mermer şömine. Salon, mutfak, banyo ve yatak odası fotoğrafları.",
                "projeler/", ld, "projeler") + f"""  <section class="page-hero short">
    {crumbs("Projeler")}
    <h1 data-r>Seçili <span class="y">projeler.</span></h1>
    <p class="lead" data-r>İstanbul ve Yalova'da tasarlayıp uyguladığımız mekânlar: salonlar, mutfaklar, banyolar, ısmarlama dolaplar ve detaylar. Her projede kapsamı ve konumu paylaşıyoruz.</p>
  </section>
{proje_html("tr")}  <section class="split proj-son">
    <div data-r><p class="label">Sıradaki proje</p><p class="h">Sizin eviniz olabilir</p></div>
    <div class="prose" data-r>
      <p>Daireniz, villanız ya da iş yeriniz için ilk görüşmede ihtiyacınızı dinler, süreç ve takvim öneririz. Planınızı <a href="/cizim-masasi/">çizim masasında</a> kabaca çizip bize gönderebilirsiniz.</p>
      <p class="links"><a class="go" href="/iletisim/">Projenizi konuşalım</a><a class="go" href="/hizmetler/">Hizmetler</a></p>
    </div>
  </section>
""" + footer()


def page_iletisim():
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("İletişim", "iletisim/")]),
          {"@type": "ContactPage", "url": f"{SITE}/iletisim/", "about": {"@id": f"{SITE}/#firma"}}]
    f = FIRMA
    return head("İletişim | Dimart Mimarlık, İstanbul ve Meerlo (Hollanda)",
                f"Dimart Mimarlık iletişim: {f['tel']}, {NL['tel']}, {f['eposta']}. İstanbul ofisi {f['adres']}, {f['ilce']} / {f['il']}; Hollanda ofisi {NL['adres']}, {NL['pk']} {NL['il']}.",
                "iletisim/", ld, "iletisim") + f"""  <section class="page-hero">
    {crumbs("İletişim")}
    <h1 data-r>Projenizi <span class="y">konuşalım.</span></h1>
    <p class="lead" data-r>Telefonla arayın ya da e-posta gönderin; ihtiyacınızı dinleyip size süreç ve takvim önerelim. Ofisimizde de ağırlamaktan memnuniyet duyarız.</p>
  </section>
  <section class="split">
    <dl class="meta reg big" data-r>
      <div><dt>telefon</dt><dd><a href="tel:{f['tel_link']}">{f['tel']}</a> (Türkiye)<br><a href="tel:{NL['tel_link']}">{NL['tel']}</a> (Hollanda)</dd></div>
      <div><dt>e-posta</dt><dd><a href="mailto:{f['eposta']}">{f['eposta']}</a></dd></div>
      <div><dt>İstanbul ofisi</dt><dd>{f['adres']},<br>{f['pk']} {f['ilce']} / {f['il']}, Türkiye<br><a href="{HARITA}" rel="noopener" target="_blank">Haritada göster</a></dd></div>
      <div><dt>Hollanda ofisi</dt><dd>{NL['adres']},<br>{NL['pk']} {NL['il']}, Hollanda<br><a href="{HARITA_NL}" rel="noopener" target="_blank">Haritada göster</a></dd></div>
      <div><dt>instagram</dt><dd><a href="{INSTAGRAM}" rel="noopener me" target="_blank">@dimart.mimarlik</a></dd></div>
    </dl>
    <div class="prose" data-r>
      <p class="label">Görüşmeye gelirken</p>
      <p>Varsa tapu ya da imar durumu belgesi, mevcut projeler ve beğendiğiniz mekânların fotoğrafları ilk görüşmeyi çok daha verimli hale getirir.</p>
      <p class="links"><a class="go" href="tel:{f['tel_link']}">Hemen arayın</a><a class="go" href="mailto:{f['eposta']}">E-posta gönderin</a></p>
    </div>
  </section>
""" + footer()


def page_kvkk():
    f = FIRMA
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("KVKK ve gizlilik", "kvkk/")]),
          {"@type": "WebPage", "url": f"{SITE}/kvkk/", "name": "KVKK aydınlatma metni ve gizlilik",
           "about": {"@id": f"{SITE}/#firma"}, "dateModified": "2026-10-22"}]
    return head("KVKK aydınlatma metni ve gizlilik | Dimart Mimarlık",
                "Dimart Mimarlık ve Müteahhitlik A.Ş. kişisel verilerin korunması aydınlatma metni, gizlilik ve çerez bilgilendirmesi.",
                "kvkk/", ld, "kvkk") + f"""  <article class="post legal-page">
    <header class="post-head">
      {crumbs("KVKK ve gizlilik")}
      <h1 data-r>KVKK aydınlatma metni <span class="y">ve gizlilik</span></h1>
      <p class="post-meta" data-r><span>Son güncelleme: 22 Ekim 2026</span></p>
    </header>
    <div class="post-body">
      <div class="prose post-text" data-r>
<p>Bu metin, 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun (KVKK) 10. maddesi uyarınca, {f['unvan']} ("Dimart") tarafından kişisel verilerinizin nasıl işlendiğini açıklamak için hazırlanmıştır.</p>

<h2>Veri sorumlusu</h2>
<p>{f['unvan']}<br>{f['adres']}, {f['pk']} {f['ilce']} / {f['il']}<br>Hollanda ofisi: {NL['adres']}, {NL['pk']} {NL['il']}, Hollanda<br>E-posta: <a href="mailto:{f['eposta']}">{f['eposta']}</a> · Telefon: <a href="tel:{f['tel_link']}">{f['tel']}</a></p>

<h2>Hangi verileri işliyoruz?</h2>
<ul>
<li><strong>Kimlik ve iletişim bilgileri:</strong> bizi aradığınızda ya da e-posta gönderdiğinizde paylaştığınız ad, soyad, telefon numarası ve e-posta adresi.</li>
<li><strong>Proje bilgileri:</strong> teklif ve proje çalışması için paylaştığınız adres, tapu, imar durumu, proje dosyaları ve fotoğraflar.</li>
<li><strong>Sözleşme ve finans bilgileri:</strong> iş ilişkisi kurulursa sözleşme, fatura ve ödeme bilgileri.</li>
<li><strong>Teknik kayıtlar:</strong> siteyi ziyaret ettiğinizde, sitenin barındırıldığı altyapı tarafından güvenlik amacıyla tutulan IP adresi, tarayıcı bilgisi ve erişim zamanı.</li>
</ul>
<p>Sitede iletişim formu, üyelik, reklam ya da ziyaretçi analizi aracı bulunmaz.</p>

<h2>Hangi amaçlarla ve hangi hukuki sebeple?</h2>
<ul>
<li>Taleplerinize yanıt vermek, keşif ve teklif hazırlamak (KVKK m. 5/2-c: sözleşmenin kurulması).</li>
<li>Tasarım, proje, ruhsat ve inşaat işlerini yürütmek (KVKK m. 5/2-c).</li>
<li>Fatura, vergi ve imar mevzuatından doğan yükümlülükleri yerine getirmek (KVKK m. 5/2-ç: hukuki yükümlülük).</li>
<li>Sitenin güvenliğini sağlamak ve kötüye kullanımı önlemek (KVKK m. 5/2-f: meşru menfaat).</li>
</ul>

<h2>Verileri kimlere aktarıyoruz?</h2>
<p>Verileriniz yalnızca yukarıdaki amaçlarla ve gerektiği ölçüde; ruhsat ve izin süreçleri için belediyeler, yapı denetim kuruluşları ve diğer yetkili kamu kurumlarıyla, işin yürütülmesi için birlikte çalıştığımız proje müellifleri ve uzmanlarla, mali yükümlülükler için mali müşavirimizle paylaşılabilir.</p>
<p>E-posta hizmetimiz (Google Workspace) ve sitenin barındırma altyapısı (Cloudflare) yurt dışında sunucuları bulunan hizmet sağlayıcılardır. Bu hizmetler aracılığıyla gerçekleşen aktarımlar KVKK'nın 9. maddesine uygun olarak yapılır.</p>

<h2>Ne kadar süre saklıyoruz?</h2>
<p>Verilerinizi işleme amacının gerektirdiği süre ve ilgili mevzuatta öngörülen saklama süreleri boyunca saklarız. Bu sürelerin sonunda verileri siler, yok eder ya da anonim hale getiririz.</p>

<h2>Haklarınız</h2>
<p>KVKK'nın 11. maddesi uyarınca; verilerinizin işlenip işlenmediğini öğrenme, işlenmişse bilgi talep etme, işlenme amacını ve amacına uygun kullanılıp kullanılmadığını öğrenme, aktarıldığı üçüncü kişileri bilme, eksik ya da yanlış işlenmişse düzeltilmesini, şartları oluştuğunda silinmesini ya da yok edilmesini isteme, bu işlemlerin aktarıldığı kişilere bildirilmesini isteme, otomatik sistemlerle analiz sonucu aleyhinize bir sonuç çıkmasına itiraz etme ve kanuna aykırı işleme nedeniyle zarara uğramanız halinde zararın giderilmesini talep etme haklarına sahipsiniz.</p>
<p>Başvurularınızı <a href="mailto:{f['eposta']}">{f['eposta']}</a> adresine e-postayla ya da yukarıdaki adresimize yazılı olarak iletebilirsiniz. Başvurunuzu en geç 30 gün içinde ücretsiz olarak sonuçlandırırız.</p>

<h2>Çerezler</h2>
<p>Bu site çerez kullanmaz. Müzik tercihiniz ve Çizim masasındaki çiziminiz yalnızca kendi tarayıcınızın yerel deposunda tutulur; bize ya da üçüncü kişilere gönderilmez ve tarayıcı ayarlarınızdan silinebilir. Yazı tipleri ve müzik dosyaları da sitenin kendi sunucusundan yüklenir.</p>
<p>Instagram ve Google Haritalar bağlantılarına tıkladığınızda ilgili platformun kendi gizlilik politikası geçerli olur.</p>
      </div>
    </div>
  </article>
""" + footer()


CIZIM_SSS = [
    ("Çizim masası nedir?",
     "Tarayıcıda çalışan ücretsiz bir taslak aracıdır. Milimetrik kâğıt üzerinde dik açılı odalar çizebilir, kapı ve pencere ekleyebilir, zemin malzemesi seçebilir ve odanın alanını metrekare olarak görebilirsiniz."),
    ("Hangi eşyaları ekleyebilirim, ölçüleri doğru mu?",
     "Oturma, yatak odası, yemek, mutfak, banyo, antre ve çalışma alanları için 46 eşya vardır: üçlü ve köşe koltuk, yatak, bebek yatağı, gardırop, yemek masası, tezgâh, eviye, ocak, buzdolabı, klozet, lavabo, duş, küvet, portmanto ve daha fazlası. Hepsi piyasadaki yaygın standart ölçülerdedir, örneğin çift kişilik yatak 160 × 200 cm, tezgâh derinliği 60 cm, klozet 40 × 70 cm. Seç aracıyla eşyaya tıklayıp sarı tutamaçla istediğiniz açıya döndürebilir, genişliğini, derinliğini ve rengini değiştirebilirsiniz."),
    ("3B görünüm nasıl çalışıyor?",
     "3B düğmesi, çizdiğiniz odaları 2,80 m duvar yüksekliğiyle, kapı ve pencere boşluklarıyla, seçtiğiniz zemin, duvar rengi ve eşyalarla birlikte gerçek bir üç boyutlu sahneye dönüştürür. Parke, mermer, traverten, terrazzo, beton, halı, keten, bouclé, kadife ve deri gerçek malzeme fotoğraflarından üretilen dokularla görünür; süpürgelik, tül perde, saksı bitki ve yemek masası üstündeki sarkıt lamba gibi ayrıntılar kendiliğinden eklenir. Fareyle sürükleyerek döndürebilir, tekerlekle yakınlaşabilir, telefonda iki parmakla gezinebilirsiniz."),
    ("Fotoğraf modu nedir?",
     "3B görünümdeyken Fotoğraf düğmesine basınca sahne büyük boyutta, yumuşak gölgeler ve köşe gölgeleriyle birkaç saniyede yeniden çizilir. Çıkan görüntüyü indirip paylaşabilir ya da bize gönderebilirsiniz."),
    ("Duvar kaplaması ve vurgu duvarı nasıl seçilir?",
     "Bir odaya tıklayınca panelde Duvar kaplaması listesi çıkar. Seçenekler boya, ahşap lambri, beyaz ve siyah mermer, traverten, seramik, tuğla, doğal taş, mikrobeton ve brüt betondur. Kaplamanın yüksekliğini (örneğin 110 cm lambri ya da 120 cm seramik, üstü boya) ve tonunu ayarlayabilirsiniz. Yalnızca bir duvarı farklı yapmak için 3B görünümde o duvara tıklayın; vurgu duvarına ayrı bir kaplama ya da boya rengi verebilirsiniz."),
    ("Gün saati ne işe yarar?",
     "3B görünümün köşesindeki Sabah, Öğle, Akşam ve Gece düğmeleri ışığı değiştirir. Sabah ve öğlen güneş farklı yönlerden girer, akşam ışığı alçak ve turuncudur, gece ise odaların tavan lambaları ve sarkıt lambalar yanar. Böylece seçtiğiniz malzeme ve renklerin günün farklı saatlerinde nasıl görüneceğini görebilirsiniz."),
    ("Kapı ve pencereleri nasıl ayarlarım?",
     "Daire giriş (çelik), oda, banyo, balkon, çift kanatlı ve sürgü kapı tiplerinden birini seçip duvara tıklayın. Kapının genişliğini, yüksekliğini, menteşe tarafını ve içe ya da dışa açılışını panelden değiştirebilir, duvar boyunca sürükleyebilirsiniz. Pencerelerde genişlik, denizlik yüksekliği ve pencere yüksekliği ayarlanır; standart, geniş, yere kadar, mutfak ve banyo penceresi hazır tipleri vardır. Her pencereye tül, fon perde, stor, zebra, jaluzi, plise ya da dikey perde takıp kapalılığını ve rengini seçebilirsiniz."),
    ("Hangi zemin malzemeleri ve duvar renkleri var?",
     "Meşe, ceviz ve balıksırtı parke, traverten, beyaz ve siyah mermer, seramik, terrazzo, hidrolik karo, mikrobeton, beton ve halı vardır. Her zeminin rengini, karo ya da tahta ölçüsünü (örneğin 60 × 60 ya da 120 × 120 cm) ve döşeme yönünü değiştirebilirsiniz. Duvar için yedi hazır renk ve dilediğiniz özel renk seçilebilir. 3B görünümde de bir odaya ya da eşyaya tıklayıp malzemesini değiştirebilirsiniz."),
    ("Oda alanı nasıl hesaplanıyor?",
     "Izgaradaki her kare 50 × 50 cm'dir. Oda kapandığında köşe noktalarından alan hesaplanır ve odanın ortasına metrekare olarak yazılır. Duvar kalınlığı hesaba katılmaz, ölçüler duvar eksenlerine göredir."),
    ("Çizdiğim planı Dimart'a nasıl gönderirim?",
     "Planı Dimart'a gönder düğmesi, odaların alanları, kenar ölçüleri, malzemeleri, kapı ve pencere sayılarıyla hazır bir e-posta açar. Görseli indir ile planın görüntüsünü kaydedip e-postaya ekleyebilirsiniz."),
    ("Çizimim kaydediliyor mu?",
     "Çiziminiz yalnızca kendi tarayıcınızda saklanır; sayfaya geri döndüğünüzde kaldığınız yerden devam edebilirsiniz. Bize siz göndermediğiniz sürece hiçbir bilgi ulaşmaz."),
]


def page_cizim():
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Çizim masası", "cizim-masasi/")]),
          {"@type": "WebApplication", "@id": f"{SITE}/cizim-masasi/#arac", "name": "Dimart Çizim masası",
           "url": f"{SITE}/cizim-masasi/", "applicationCategory": "DesignApplication", "operatingSystem": "Tarayıcı",
           "inLanguage": "tr-TR", "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "TRY"},
           "description": "Tarayıcıda dik açılı oda planı çizme, kapı ve pencere ekleme, standart ölçülerde mobilya, mutfak ve banyo elemanları yerleştirme, zemin malzemesi ve duvar rengi seçme, gerçek 3B görünüm ve metrekare hesaplama aracı.",
           "provider": {"@id": f"{SITE}/#firma"}},
          faq_ld(CIZIM_SSS)]
    araclar = [("duvar", "Duvar", True), ("kapi", "Kapı", False), ("pencere", "Pencere", False), ("esya", "Eşya", False),
               ("zemin", "Zemin", False), ("boya", "Duvar rengi", False), ("sec", "Seç", False), ("3b", "3B", False)]
    btn = "".join(f'<button type="button" data-arac="{a}" aria-pressed="{"true" if on else "false"}">{n}</button>' for a, n, on in araclar)
    return head("Çizim masası: online oda planı çizme ve metrekare hesaplama | Dimart Mimarlık",
                "Ücretsiz online çizim masası: oda planı çizin, kapı, pencere ve standart ölçülerde eşya yerleştirin, zemin ve duvar rengi seçin, 3B gezin, metrekareyi hesaplayın.",
                "cizim-masasi/", ld, "cizim") + f"""  <section class="page-hero short">
    {crumbs("Çizim masası")}
    <h1 data-r>Her şey bir çizgiyle <span class="y">başlar.</span></h1>
    <p class="lead" data-r>Hayalinizdeki mekânın ilk taslağını burada çizin. Odalarınızı oluşturun, kapı ve pencereleri yerleştirin; koltuktan yatağa, eviyeden klozete standart ölçülerde eşyaları yerleştirin, zemin malzemesini ve duvar rengini seçin, sonra mekânın içinde 3B gezinin. Alanlar kendiliğinden hesaplanır. Hazır olunca taslağı bize gönderin, gerisini birlikte çizelim.</p>
  </section>
  <section class="masa" id="masa" aria-label="Çizim masası" data-js="/assets/cizim.js?v={surum('cizim.js')}">
    <div class="masa-bar">
      <div class="masa-araclar" role="group" aria-label="Araçlar">{btn}</div>
      <div class="masa-isler"><button type="button" data-is="geri">Geri al</button><button type="button" data-is="temizle">Temizle</button><button type="button" data-is="indir">Görseli indir</button><button type="button" data-is="foto">Fotoğraf</button></div>
    </div>
    <div class="masa-govde">
      <div class="masa-sahne">
        <canvas class="masa-kagit" aria-label="Çizim alanı: tıklayarak oda köşeleri ekleyin"></canvas>
        <div class="masa-3b" data-3b aria-label="3B görünüm"></div>
        <div class="masa-zum" role="group" aria-label="Yakınlaştırma"><button type="button" data-zum="+" aria-label="Yakınlaştır">+</button><button type="button" data-zum="-" aria-label="Uzaklaştır">−</button><button type="button" data-zum="sig">Sığdır</button></div>
      </div>
      <aside class="masa-panel" data-panel aria-label="Seçenekler"></aside>
      <button type="button" class="masa-panel-tut" data-panel-tut>Seçenekler</button>
    </div>
    <div class="masa-alt">
      <p class="masa-ipucu" data-ipucu aria-live="polite">Tıklayarak köşeleri ekleyin, ilk köşeye tıklayınca oda kapanır.</p>
      <p class="masa-toplam" data-toplam>0 oda · 0 eşya · 0,00 m²</p>
      <button type="button" class="go" data-is="gonder">Planı Dimart'a gönder</button>
    </div>
    <p class="masa-not">Bir kare 50 × 50 cm · Duvar yüksekliği 2,80 m · Seç ile tıklayın, sarı tutamaçla döndürün · R döndürür, oklar kaydırır, Delete siler, Ctrl/Cmd + D kopyalar, Ctrl/Cmd + Z geri alır</p>
  </section>
  <section class="qa" aria-labelledby="sss">
    <div class="sec-head" data-r><h2 class="label" id="sss">Sık sorulan sorular</h2><p class="h">Çizim masası</p></div>
    <div class="faq">
{faq_html(CIZIM_SSS)}
    </div>
  </section>
""" + footer()


def page_404():
    return head("Sayfa bulunamadı | Dimart Mimarlık", "Aradığınız sayfa bulunamadı.", "404.html", [ORG], "404").replace(
        '<link rel="canonical" href="https://dimartmimarlik.com/404.html">\n', '').replace(
        'index, follow, max-image-preview:large', 'noindex') + """  <section class="page-hero">
    <h1 data-r>Bu çizgi bir yere <span class="y">varmıyor.</span></h1>
    <p class="lead" data-r>Aradığınız sayfa taşınmış ya da hiç var olmamış olabilir.</p>
    <p class="links" data-r><a class="go" href="/">Ana sayfaya dönün</a></p>
  </section>
""" + footer()


AYLAR = ["Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran", "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"]


def tarih_tr(t):
    y, m, g = t.split("-")
    return f"{int(g)} {AYLAR[int(m) - 1]} {y}"


def yazi_listesi(yazilar):
    return "\n".join(f"""    <li data-r><a href="/blog/{y['slug']}/" data-cursor="Oku">
      <time datetime="{y['tarih']}">{tarih_tr(y['tarih'])}</time>
      <span class="bt">{y['baslik']}</span>
      <span class="bk">{y['kategori']}</span>
    </a></li>""" for y in yazilar)


def page_blog():
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Blog", "blog/")]),
          {"@type": "Blog", "@id": f"{SITE}/blog/#blog", "url": f"{SITE}/blog/", "name": "Dimart Mimarlık Blog",
           "inLanguage": "tr-TR", "publisher": {"@id": f"{SITE}/#firma"},
           "blogPost": [{"@type": "BlogPosting", "headline": y["baslik"], "url": f"{SITE}/blog/{y['slug']}/",
                         "datePublished": y["tarih"]} for y in YAZILAR]}]
    return head("Blog: mimarlık, iç mimarlık, ruhsat ve inşaat rehberleri | Dimart Mimarlık",
                "İl özel idaresinden ruhsat, iskân, daire tadilatında izin, fuar standı, banyo tadilatı, mutfak yenileme, antre ve perde seçimi, duvar çıtalama, kış bahçesi, küçük daire döşemek, villa inşaatı, ofis iç mimarisi, anahtar teslim inşaat, yapı ruhsatı ve tadilat bütçesi üzerine Dimart Mimarlık'ın hazırladığı rehberler.",
                "blog/", ld, "blog") + f"""  <section class="page-hero">
    {crumbs("Blog")}
    <h1 data-r>Çizgiden <span class="y">notlar.</span></h1>
    <p class="lead" data-r>Proje, ruhsat, inşaat ve iç mimarlık üzerine sahada öğrendiklerimizi yazıyoruz. Karar vermeden önce okumanız gerekenler, sade bir dille.</p>
  </section>
  <section class="blog-list" aria-label="Yazılar">
    <ol>
{yazi_listesi(YAZILAR)}
    </ol>
  </section>
""" + footer()


def yazi_foto(ps, fa, cls="post-foto"):
    p = next(x for x in PROJE_FOTO if x["slug"] == ps)
    f = next(x for x in p["fotolar"] if x["ad"] == fa)
    return (f'<figure class="{cls}" data-r><div class="frame">{foto_img(p, f, "tr", "(max-width: 860px) 90vw, 34vw")}</div>'
            f'<figcaption>{f["cap"][0]} · <a href="/projeler/{ps}/">{p["ad"][0]}, {p["yer"][0]}</a></figcaption></figure>')


def yazi_govde(y):
    return re.sub(r"\[\[foto:([^/\]]+)/([^\]]+)\]\]", lambda m: yazi_foto(m.group(1), m.group(2), "post-foto ic"), y["govde"])


def yazi_gorsel(y):
    if y.get("foto"):
        return SITE + foto_boyut(*y["foto"])[-1][0]
    return f"{SITE}/assets/dimart-paylasim.jpg"


KAT_HIZMET = {"Proje ve ruhsat": ("proje-ve-ruhsat/", "Proje ve ruhsat hizmeti"), "Tadilat": ("tadilat-renovasyon/", "Tadilat hizmeti"),
              "İç mimarlık": ("ic-mimarlik/", "İç mimarlık hizmeti"), "Fuar standı": ("fuar-standi/", "Fuar standı hizmeti"),
              "İnşaat": ("anahtar-teslim-insaat/", "Anahtar teslim inşaat"), "Rehber": ("", "Hizmetler")}


def page_yazi(y):
    url = f"{SITE}/blog/{y['slug']}/"
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Blog", "blog/"), (y["kisa"], f"blog/{y['slug']}/")]),
          {"@type": "BlogPosting", "@id": f"{url}#yazi", "headline": y["baslik"], "description": y["aciklama"],
           "abstract": y["ozet"], "datePublished": y["tarih"], "dateModified": y.get("guncel", y["tarih"]), "inLanguage": "tr-TR",
           "url": url, "mainEntityOfPage": url, "articleSection": y["kategori"],
           "author": {"@id": f"{SITE}/#firma"}, "publisher": {"@id": f"{SITE}/#firma"},
           "image": yazi_gorsel(y), "isPartOf": {"@id": f"{SITE}/blog/#blog"}},
          faq_ld(y["sss"])]
    diger = [o for o in YAZILAR if o["slug"] != y["slug"]][:3]
    return head(f"{y['baslik']} | Dimart Mimarlık", y["aciklama"], f"blog/{y['slug']}/", ld, "yazi") + f"""  <article class="post">
    <header class="post-head">
      <nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><a href="/blog/">Blog</a><span>/</span><span>{y['kategori']}</span></nav>
      <h1 data-r>{y['baslik']}</h1>
      <p class="post-meta" data-r><time datetime="{y['tarih']}">{tarih_tr(y['tarih'])}</time>{f"<span>güncellendi {tarih_tr(y['guncel'])}</span>" if y.get("guncel") else ""}<span>{y['kategori']}</span><span>Dimart Mimarlık</span></p>
    </header>
    {yazi_foto(*y["foto"], "post-frame post-foto") if y.get("foto") else frame(y["cizim"], "post-frame")}
    <div class="post-body">
      <aside class="kisaca" data-r><p class="label">Kısaca</p><p>{y['ozet']}</p></aside>
      <div class="prose post-text" data-r>{yazi_govde(y)}</div>
      <section class="post-faq" aria-labelledby="sss">
        <h2 class="label" id="sss">Sık sorulan sorular</h2>
        <div class="faq">
{faq_html(y['sss'])}
        </div>
      </section>
      <aside class="post-cta" data-r>
        <p>Projeniz için bu adımları birlikte planlayalım.</p>
        <p class="links"><a class="go" href="/iletisim/">Projenizi konuşalım</a><a class="go" href="/hizmetler/{KAT_HIZMET[y['kategori']][0]}">{KAT_HIZMET[y['kategori']][1]}</a></p>
      </aside>
    </div>
  </article>
  <section class="blog-list more" aria-labelledby="diger">
    <h2 class="label" id="diger" data-r>Diğer yazılar</h2>
    <ol>
{yazi_listesi(diger)}
    </ol>
  </section>
""" + footer()


def bolge_listesi(bolgeler):
    return "\n".join(f'      <li data-r style="--d:{i % 3}"><a href="/bolgeler/{b['slug']}/"><span class="n">{i + 1:02d}</span><h3>{b['ad']}</h3><p>{b['ozet']}</p></a></li>'
                     for i, b in enumerate(bolgeler))


def page_bolgeler():
    url = f"{SITE}/bolgeler/"
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Hizmet bölgeleri", "bolgeler/")]),
          {"@type": "CollectionPage", "url": url, "name": "İstanbul Anadolu Yakası hizmet bölgeleri",
           "about": {"@id": f"{SITE}/#firma"},
           "hasPart": [{"@type": "WebPage", "name": f"{b['ad']} mimarlık ve iç mimarlık", "url": f"{url}{b['slug']}/"} for b in BOLGELER]}]
    adlar = ", ".join(b["ad"] for b in BOLGELER)
    return head("Anadolu Yakası mimarlık, iç mimarlık ve tadilat: hizmet bölgeleri | Dimart Mimarlık",
                f"Dimart Mimarlık İstanbul Anadolu Yakası'nda mimari tasarım, iç mimarlık, tadilat ve anahtar teslim inşaat yapıyor: {adlar}.",
                "bolgeler/", ld, "bolgeler") + f"""  <section class="page-hero">
    {crumbs("Hizmet bölgeleri")}
    <h1 data-r>Anadolu Yakası'nda, <span class="y">yakınınızdayız.</span></h1>
    <p class="lead" data-r>Ofisimiz Sancaktepe'de. Anadolu Yakası'nın her ilçesinde mimari tasarım, iç mimarlık, tadilat ve anahtar teslim inşaat yapıyoruz. Yakın olmak; keşfe çabuk gelmek, şantiyeyi sık görmek ve işi yakından takip etmek demek.</p>
  </section>
  <section class="areas bolge-liste" aria-labelledby="ilceler">
    <div class="sec-head" data-r><h2 class="label" id="ilceler">İlçeler</h2><p class="h">Çalıştığımız bölgeler</p></div>
    <ol>
{bolge_listesi(BOLGELER)}
    </ol>
  </section>
  <section class="split rev">
    <div data-r><h2 class="label">Diğer ilçeler</h2><p class="h">Listede yoksa da sorun</p></div>
    <div class="prose" data-r>
      <p>{", ".join(DIGER)} gibi komşu ilçelerdeki projeleri de üstleniyoruz. Ofislerimiz Türkiye ve Hollanda'da; Anadolu Yakası dışındaki işler için de bizi arayabilirsiniz.</p>
      <p class="links"><a class="go" href="/iletisim/">Projenizi konuşalım</a><a class="go" href="/hizmetler/">Hizmetler</a></p>
    </div>
  </section>
""" + footer()


def bolge_ek_html(b):
    if not b.get("ek"):
        return ""
    parca = "\n".join(f"      <h3>{a}</h3>\n      <p>{t}</p>" for a, t in b["ek"])
    return f"""  <section class="split rev" aria-labelledby="bek">
    <div data-r><h2 class="label" id="bek">{b['ad']} yakından</h2><p class="h">Mahalle mahalle sık yaptığımız işler</p></div>
    <div class="prose" data-r>
{parca}
    </div>
  </section>
"""


def page_bolge(b):
    url = f"{SITE}/bolgeler/{b['slug']}/"
    alan = {"@type": "AdministrativeArea", "name": f"{b['ad']}, İstanbul",
            "containedInPlace": {"@type": "City", "name": "İstanbul"}}
    ld = [ORG, crumbs_ld([("Ana sayfa", ""), ("Hizmet bölgeleri", "bolgeler/"), (b["ad"], f"bolgeler/{b['slug']}/")]),
          {"@type": "WebPage", "@id": f"{url}#sayfa", "url": url, "name": f"{b['ad']} mimarlık, iç mimarlık ve tadilat",
           "about": {"@id": f"{SITE}/#firma"}, "inLanguage": "tr-TR"}]
    ld += [{"@type": "Service", "name": f"{ad} · {b['ad']}",
            "serviceType": ad, "description": aciklama, "provider": {"@id": f"{SITE}/#firma"}, "areaServed": alan}
           for ad, aciklama in b["isler"]]
    ld.append(faq_ld(b["sss"]))
    isler = "\n".join(f'      <li data-r style="--d:{i % 2}"><span class="n">{i + 1:02d}</span><h3>{a}</h3><p>{t}</p></li>'
                      for i, (a, t) in enumerate(b["isler"]))
    diger = [o for o in BOLGELER if o["slug"] != b["slug"]]
    komsu = " · ".join(f'<a href="/bolgeler/{o["slug"]}/">{o["ad"]}</a>' for o in diger)
    return head(f"{b['ad']} iç mimarlık ofisi, mimarlık ve tadilat | Dimart Mimarlık",
                f"{b['de']} mimari tasarım, iç mimarlık, tadilat ve anahtar teslim inşaat. {b['ozet']} Keşif için: {FIRMA['tel']}.",
                f"bolgeler/{b['slug']}/", ld, "bolge") + f"""  <section class="page-hero">
    <nav class="crumbs" aria-label="Konum"><a href="/">Ana sayfa</a><span>/</span><a href="/bolgeler/">Hizmet bölgeleri</a><span>/</span><span>{b['ad']}</span></nav>
    <h1 data-r>{b['de']} mimarlık, <span class="y">iç mimarlık ve tadilat.</span></h1>
    <p class="lead" data-r>{b['ozet']} Tasarımı yapan ekip uygulamayı da yürütür; keşiften teslime tek muhatapla çalışırsınız.</p>
  </section>
  <section class="split">
    <dl class="meta reg" data-r>
      <div><dt>ilçe</dt><dd>{b['ad']}, İstanbul</dd></div>
      <div><dt>mahalleler</dt><dd>{" · ".join(b['mahalle'])} ve çevresi</dd></div>
      <div><dt>hizmetler</dt><dd>Mimari tasarım · İç mimarlık · Proje ve ruhsat · Tadilat · Anahtar teslim inşaat</dd></div>
      <div><dt>keşif</dt><dd><a href="tel:{FIRMA['tel_link']}">{FIRMA['tel']}</a> · <a href="mailto:{FIRMA['eposta']}">{FIRMA['eposta']}</a></dd></div>
    </dl>
    <div class="prose" data-r>
      <p class="label">{b['ad']} ve yapıları</p>
      <p>{b['doku']}</p>
      <p>{b['not']}</p>
    </div>
  </section>
  <section class="areas" aria-labelledby="isler">
    <div class="sec-head" data-r><h2 class="label" id="isler">{b['ad']} için</h2><p class="h">En çok istenen işler</p></div>
    <ol>
{isler}
    </ol>
  </section>
{bolge_ek_html(b)}{bolge_proje_html(b)}  <section class="qa" aria-labelledby="sss">
    <div class="sec-head" data-r><h2 class="label" id="sss">Sık sorulan sorular</h2><p class="h">{b['ad']} için merak edilenler</p></div>
    <div class="faq">
{faq_html(b['sss'])}
    </div>
  </section>
  <section class="split rev">
    <div data-r><h2 class="label">Projenizi konuşalım</h2><p class="h">Önce yerinde görelim</p></div>
    <div class="prose" data-r>
      <p>{b['de']} bir projeniz varsa arayın ya da yazın; yerinde keşif yapıp ihtiyacınızı ve bütçenizi dinleyelim, size kapsam ve takvim önerelim. Planınızı <a href="/cizim-masasi/">çizim masasında</a> kabaca çizip bize gönderebilirsiniz de.</p>
      <p class="links"><a class="go" href="tel:{FIRMA['tel_link']}">Hemen arayın</a><a class="go" href="/iletisim/">İletişim</a></p>
      <p class="bolge-komsu"><span class="label">Diğer bölgeler</span><br>{komsu}</p>
    </div>
  </section>
""" + footer()


def llms():
    f = FIRMA
    svc = "\n".join(f"- [{h['ad']}]({SITE}/hizmetler/{h['slug']}/): {h['ozet']}" for h in HIZMET_SAYFALARI)
    sss = "\n".join(f"- {q} {a}" for q, a in SSS)
    yazilar = "\n".join(f"- [{y['baslik']}]({SITE}/blog/{y['slug']}/): {y['ozet']}" for y in YAZILAR)
    return f"""# {f['unvan']}

> İstanbul merkezli, Hollanda'da (Meerlo) da ofisi bulunan mimarlık ve müteahhitlik firması. Mimari tasarım, iç mimarlık, villa ve konut inşaatı, tadilat ve renovasyon, proje ve ruhsat ve anahtar teslim uygulamayı tek ekiple yürütür; fuar standı tasarlar ve kurar. İstanbul dışındaki projeleri de üstlenir. Slogan: "Her şey bir çizgiyle başlar." (EN: "Everything begins with a line.", NL: "Alles begint met een lijn.")

## Hizmetler
{svc}

## İletişim
- Adres: {f['adres']}, {f['pk']} {f['ilce']} / {f['il']}, Türkiye
- Telefon: {f['tel']} (Türkiye), {NL['tel']} (Hollanda)
- Hollanda ofisi: {NL['adres']}, {NL['pk']} {NL['il']}, Hollanda
- E-posta: {f['eposta']}
- Web: {SITE}/
- Instagram: {INSTAGRAM}
- Ofisler: İstanbul (merkez) ve Meerlo, Hollanda

## Sayfalar
- [Stüdyo]({SITE}/studyo/): yaklaşım ve çalışma bölgesi
- [Hizmetler]({SITE}/hizmetler/): hizmetlerin ayrıntıları
- [Projeler]({SITE}/projeler/): {PROJE_OZET}
- [Blog]({SITE}/blog/): rehberler
- [Hizmet bölgeleri]({SITE}/bolgeler/): İstanbul Anadolu Yakası ilçeleri ({", ".join(b["ad"] for b in BOLGELER)})
- [İletişim]({SITE}/iletisim/)

## Sık sorulan sorular
{sss}

## Blog yazıları
{yazilar}

## English
- [Home]({SITE}/en/): architecture and construction firm with offices in Istanbul and Meerlo (NL), design to turnkey
- [Services]({SITE}/en/services/): [interior design]({SITE}/en/services/interior-design/), [exhibition stands]({SITE}/en/services/exhibition-stands/)
- [Projects]({SITE}/en/projects/)
- [Studio]({SITE}/en/studio/)
- [Contact]({SITE}/en/contact/)

## Nederlands
- [Home]({SITE}/nl/): architect en aannemer met kantoren in Meerlo en Istanbul
- [Diensten]({SITE}/nl/diensten/): [interieurontwerp]({SITE}/nl/diensten/interieurontwerp/), [beursstands]({SITE}/nl/diensten/beursstands/)
- [Projecten]({SITE}/nl/projecten/)
- [Studio]({SITE}/nl/studio/)
- [Contact]({SITE}/nl/contact/)
"""


PAGES = {
    "index.html": page_home,
    "studyo/index.html": page_studyo,
    "hizmetler/index.html": page_hizmetler,
    "projeler/index.html": page_projeler,
    "iletisim/index.html": page_iletisim,
    "blog/index.html": page_blog,
    "kvkk/index.html": page_kvkk,
    "cizim-masasi/index.html": page_cizim,
}
PAGES["bolgeler/index.html"] = page_bolgeler
for _b in BOLGELER:
    PAGES[f"bolgeler/{_b['slug']}/index.html"] = (lambda b=_b: page_bolge(b))
for _p in PROJE_FOTO:
    for _l in DILLER:
        PAGES[f"{PROJE_YOL[_l]}{_p['slug']}/index.html"] = (lambda p=_p, l=_l: page_proje(p, l))
for _h in HIZMET_SAYFALARI:
    for _l in (["tr"] + [d for d in ("en", "nl") if d in _h]):
        PAGES[f"{HIZMET_YOL[_l]}{hizmet_metin(_h, _l)['slug']}/index.html"] = (lambda h=_h, l=_l: page_hizmet(h, l))
for _y in YAZILAR:
    PAGES[f"blog/{_y['slug']}/index.html"] = (lambda y=_y: page_yazi(y))

if __name__ == "__main__":
    import en
    import nl
    PAGES.update(en.PAGES)
    PAGES.update(nl.PAGES)
    for path, fn in PAGES.items():
        out = ROOT / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(fn(), encoding="utf-8")
    (ROOT / "404.html").write_text(page_404(), encoding="utf-8")
    def resimler(p):
        yol = p.replace("index.html", "")
        if yol in PROJE_YOL.values():
            secim = PROJE_FOTO
        else:
            secim = [x for x in PROJE_FOTO if yol in (f"{v}{x['slug']}/" for v in PROJE_YOL.values())]
        return "".join(f"<image:image><image:loc>{SITE}{foto_boyut(x['slug'], f['ad'])[-1][0]}</image:loc></image:image>"
                       for x in secim for f in x["fotolar"])
    YENI = "2026-12-08"
    yazi_t = {f"blog/{y['slug']}/index.html": y.get("guncel", y["tarih"]) for y in YAZILAR}
    def lastmod(p):
        if p in yazi_t:
            return max(yazi_t[p], "2026-11-09")
        if p.startswith(tuple(HIZMET_YOL.values())) or p in ("blog/index.html", "bolgeler/pendik/index.html", "llms.txt"):
            return YENI
        return "2026-11-09" if "proje" in p or p == "index.html" else "2026-10-23"
    urls = "\n".join(f"  <url><loc>{SITE}/{p.replace('index.html', '')}</loc><lastmod>{lastmod(p)}</lastmod>{resimler(p)}</url>" for p in PAGES)
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n{urls}\n</urlset>\n',
        encoding="utf-8")
    (ROOT / "llms.txt").write_text(llms(), encoding="utf-8")
    print("ok", len(PAGES))
