from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.spinner import Spinner
from kivy.clock import Clock
from kivy.core.window import Window

from random import randint
import sqlite3


Window.clearcolor = (0.02, 0.02, 0.05, 1)


kartlar = [
    [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31,
     33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63],

    [2, 3, 6, 7, 10, 11, 14, 15, 18, 19, 22, 23, 26, 27, 30, 31,
     34, 35, 38, 39, 42, 43, 46, 47, 50, 51, 54, 55, 58, 59, 62, 63],

    [4, 5, 6, 7, 12, 13, 14, 15, 20, 21, 22, 23, 28, 29, 30, 31,
     36, 37, 38, 39, 44, 45, 46, 47, 52, 53, 54, 55, 60, 61, 62, 63],

    [8, 9, 10, 11, 12, 13, 14, 15, 24, 25, 26, 27, 28, 29, 30, 31,
     40, 41, 42, 43, 44, 45, 46, 47, 56, 57, 58, 59, 60, 61, 62, 63],

    [16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
     48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63],

    [32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47,
     48, 49, 50, 51, 52, 53, 54, 55, 56, 57, 58, 59, 60, 61, 62, 63]
]


class Veritabani:

    def __init__(self):

        self.baglanti = sqlite3.connect("skorlar.db")
        self.imlec = self.baglanti.cursor()

        self.imlec.execute("""
        CREATE TABLE IF NOT EXISTS skorlar(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            kullanici TEXT,
            sonuc TEXT,
            sure INTEGER
        )
        """)

        self.baglanti.commit()

    def skor_ekle(self, kullanici, sonuc, sure):

        self.imlec.execute("""
        INSERT INTO skorlar(kullanici, sonuc, sure)
        VALUES(?,?,?)
        """, (kullanici, sonuc, sure))

        self.baglanti.commit()

    def skorlari_getir(self):

        self.imlec.execute("""
        SELECT kullanici, sonuc, sure
        FROM skorlar
        ORDER BY id DESC
        LIMIT 10
        """)

        return self.imlec.fetchall()


veritabani = Veritabani()


class MenuScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        layout = BoxLayout(
            orientation='vertical',
            padding=25,
            spacing=20
        )

        baslik = Label(
            text='⚡ NEON SAYI TAHMİNİ ⚡',
            font_size=34,
            bold=True
        )

        tahmin_btn = Button(
            text='🎮 NEON TAHMİN MODU 🎮',
            size_hint=(1, 0.18),
            background_color=(0, 1, 1, 1)
        )

        kart_btn = Button(
            text='Kart Oyunu',
            size_hint=(1, 0.18),
            background_color=(0.2, 1, 0.5, 1)
        )

        skor_btn = Button(
            text='Skor Tablosu',
            size_hint=(1, 0.18),
            background_color=(1, 0, 0.6, 1)
        )

        tahmin_btn.bind(on_press=self.tahmin_git)
        kart_btn.bind(on_press=self.kart_git)
        skor_btn.bind(on_press=self.skor_git)

        layout.add_widget(baslik)
        layout.add_widget(tahmin_btn)
        layout.add_widget(kart_btn)
        layout.add_widget(skor_btn)

        self.add_widget(layout)

    def tahmin_git(self, instance):
        self.manager.current = 'oyun'

    def kart_git(self, instance):
        self.manager.current = 'kart'

    def skor_git(self, instance):
        self.manager.current = 'skor'


class OyunScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.sayi = randint(1, 100)
        self.hak = 10
        self.sure = 60

        layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=15
        )

        self.baslik = Label(
            text='🎮 NEON TAHMİN MODU 🎮',
            font_size=30
        )

        self.kullanici = TextInput(
            hint_text='Kullanıcı Adı',
            multiline=False,
            size_hint=(1, None),
            height=55
        )

        self.zorluk = Spinner(
            text='Kolay',
            values=('Kolay', 'Zor'),
            size_hint=(1, None),
            height=55
        )

        self.baslat_btn = Button(
            text='Oyunu Başlat',
            size_hint=(1, None),
            height=60,
            background_color=(0.2, 1, 0.5, 1)
        )

        self.baslat_btn.bind(on_press=self.oyunu_baslat)

        self.giris = TextInput(
            hint_text='1-100 arası tahmin',
            multiline=False,
            input_filter='int',
            size_hint=(1, None),
            height=55
        )

        self.tahmin_btn = Button(
            text='Tahmin Et',
            size_hint=(1, None),
            height=60,
            background_color=(0, 1, 1, 1)
        )

        self.tahmin_btn.bind(on_press=self.tahmin_et)

        self.durum = Label(
            text='Oyunu başlat 🎮',
            font_size=20
        )

        self.hak_label = Label(
            text='Kalan Hak: 10',
            font_size=18
        )

        self.sure_label = Label(
            text='Süre: 60',
            font_size=18
        )

        menu_btn = Button(
            text='Menüye Dön',
            size_hint=(1, None),
            height=55,
            background_color=(1, 0.1, 0.3, 1)
        )

        menu_btn.bind(on_press=self.menu)

        layout.add_widget(self.baslik)
        layout.add_widget(self.kullanici)
        layout.add_widget(self.zorluk)
        layout.add_widget(self.baslat_btn)
        layout.add_widget(self.giris)
        layout.add_widget(self.tahmin_btn)
        layout.add_widget(self.durum)
        layout.add_widget(self.hak_label)
        layout.add_widget(self.sure_label)
        layout.add_widget(menu_btn)

        self.add_widget(layout)

    def oyunu_baslat(self, instance):

        self.sayi = randint(1, 100)

        if self.zorluk.text == 'Kolay':
            self.hak = 10
        else:
            self.hak = 5

        self.sure = 60

        self.hak_label.text = f'Kalan Hak: {self.hak}'
        self.sure_label.text = f'Süre: {self.sure}'
        self.durum.text = 'Oyun başladı 🚀'

        Clock.unschedule(self.zaman_azalt)
        Clock.schedule_interval(self.zaman_azalt, 1)

    def zaman_azalt(self, dt):

        self.sure -= 1
        self.sure_label.text = f'Süre: {self.sure}'

        if self.sure <= 0:

            self.durum.text = 'Süre doldu ⏰'

            veritabani.skor_ekle(
                self.kullanici.text,
                'Süre Doldu',
                0
            )

            return False

    def tahmin_et(self, instance):

        if self.giris.text == '':
            self.durum.text = 'Sayı gir!'
            return

        tahmin = int(self.giris.text)

        if tahmin > self.sayi:
            self.durum.text = 'Daha küçük sayı dene 📉'

        elif tahmin < self.sayi:
            self.durum.text = 'Daha büyük sayı dene 📈'

        else:

            self.durum.text = 'Kazandın 🎉'

            veritabani.skor_ekle(
                self.kullanici.text,
                'Kazandı',
                self.sure
            )

            Clock.unschedule(self.zaman_azalt)
            return

        self.hak -= 1
        self.hak_label.text = f'Kalan Hak: {self.hak}'

        if self.hak <= 0:

            self.durum.text = f'Kaybettin 😢 Sayı: {self.sayi}'

            veritabani.skor_ekle(
                self.kullanici.text,
                'Kaybetti',
                self.sure
            )

            Clock.unschedule(self.zaman_azalt)

    def menu(self, instance):
        self.manager.current = 'menu'


class KartScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.sayi = 0
        self.kart_index = 0

        self.layout = BoxLayout(
            orientation='vertical',
            padding=10,
            spacing=10
        )

        self.kart_label = Label(
            text='1. Kart',
            font_size=28
        )

        self.grid = GridLayout(
            cols=4,
            spacing=5,
            size_hint=(1, 0.7)
        )

        btn_layout = BoxLayout(
            size_hint=(1, 0.2),
            spacing=10
        )

        evet_btn = Button(
            text='Var',
            background_color=(0.2, 1, 0.5, 1)
        )

        hayir_btn = Button(
            text='Yok',
            background_color=(1, 0.1, 0.3, 1)
        )

        menu_btn = Button(
            text='Menü',
            background_color=(0, 1, 1, 1)
        )

        evet_btn.bind(on_press=self.evet)
        hayir_btn.bind(on_press=self.hayir)
        menu_btn.bind(on_press=self.menu)

        btn_layout.add_widget(evet_btn)
        btn_layout.add_widget(hayir_btn)
        btn_layout.add_widget(menu_btn)

        self.layout.add_widget(self.kart_label)
        self.layout.add_widget(self.grid)
        self.layout.add_widget(btn_layout)

        self.add_widget(self.layout)

        self.karti_goster()

    def karti_goster(self):

        self.grid.clear_widgets()

        for numara in kartlar[self.kart_index]:

            lbl = Label(
                text=str(numara),
                font_size=20
            )

            self.grid.add_widget(lbl)

    def evet(self, instance):

        self.sayi += 2 ** self.kart_index
        self.sonraki()

    def hayir(self, instance):
        self.sonraki()

    def sonraki(self):

        self.kart_index += 1

        if self.kart_index < len(kartlar):

            self.kart_label.text = f'{self.kart_index + 1}. Kart'
            self.karti_goster()

        else:

            self.grid.clear_widgets()

            sonuc = Label(
                text=f'Tuttuğun sayı: {self.sayi} 🎯',
                font_size=30
            )

            self.grid.add_widget(sonuc)

            self.kart_index = 0
            self.sayi = 0

    def menu(self, instance):
        self.manager.current = 'menu'


class SkorScreen(Screen):

    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        self.layout = BoxLayout(
            orientation='vertical',
            padding=20,
            spacing=10
        )

        baslik = Label(
            text='Skor Tablosu',
            font_size=32
        )

        self.skorlar_label = Label(
            text='',
            font_size=18
        )

        yenile_btn = Button(
            text='Yenile',
            size_hint=(1, 0.15),
            background_color=(0.2, 1, 0.5, 1)
        )

        menu_btn = Button(
            text='Menüye Dön',
            size_hint=(1, 0.15),
            background_color=(1, 0.1, 0.3, 1)
        )

        yenile_btn.bind(on_press=self.skorlari_goster)
        menu_btn.bind(on_press=self.menu)

        self.layout.add_widget(baslik)
        self.layout.add_widget(self.skorlar_label)
        self.layout.add_widget(yenile_btn)
        self.layout.add_widget(menu_btn)

        self.add_widget(self.layout)

    def skorlari_goster(self, instance=None):

        skorlar = veritabani.skorlari_getir()

        metin = ''

        for skor in skorlar:

            metin += (
                f'Kullanıcı: {skor[0]}\n'
                f'Sonuç: {skor[1]}\n'
                f'Süre: {skor[2]}\n\n'
            )

        self.skorlar_label.text = metin

    def on_pre_enter(self):
        self.skorlari_goster()

    def menu(self, instance):
        self.manager.current = 'menu'


class TahminApp(App):

    def build(self):

        sm = ScreenManager()

        sm.add_widget(MenuScreen(name='menu'))
        sm.add_widget(OyunScreen(name='oyun'))
        sm.add_widget(KartScreen(name='kart'))
        sm.add_widget(SkorScreen(name='skor'))

        return sm


TahminApp().run()
