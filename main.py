import os
from kivy.lang import Builder
from kivy.core.audio import SoundLoader
from kivy.clock import Clock
from kivy.utils import platform
from kivymd.app import MDApp
from kivymd.uix.tab import MDTabsBase
from kivy.uix.floatlayout import FloatLayout
from kivymd.uix.list import TwoLineListItem

# Supported audio formats definition
SUPPORTED_FORMATS = (".mp3", ".flac", ".m4a", ".wav", ".ogg")

KV = '''
MDBoxLayout:
    orientation: 'vertical'
    md_bg_color: 0.05, 0.05, 0.05, 1

    MDTopAppBar:
        title: "Mister-Flasheur IA Player"
        md_bg_color: 0.1, 0.1, 0.1, 1
        elevation: 4

    MDBoxLayout:
        adaptive_height: True
        padding: "10dp"
        spacing: "8dp"
        MDTextField:
            id: search_field
            hint_text: "Ask the AI..."
            mode: "round"
            fill_color_normal: 0.15, 0.15, 0.15, 1
        MDIconButton:
            icon: "microphone"
            md_bg_color: 0.2, 0.4, 0.9, 1
            on_release: app.voice_command()
        MDIconButton:
            icon: "music-note-search"
            md_bg_color: 0.8, 0.2, 0.2, 1
            on_release: app.humming_search()

    MDTabs:
        id: tabs
        on_tab_switch: app.on_tab_switch(*args)
        background_color: 0.1, 0.1, 0.1, 1

    ScrollView:
        MDList:
            id: song_list

    MDCard:
        orientation: 'vertical'
        size_hint_y: None
        height: "180dp"
        md_bg_color: 0.1, 0.1, 0.1, 1
        radius: [25, 25, 0, 0]
        padding: "15dp"

        MDSlider:
            id: progress_bar
            min: 0
            max: 100
            value: 0
            color: 0.2, 0.6, 1, 1
            on_touch_up: if self.collide_point(*args[1].pos): app.seek_music(self.value)

        MDBoxLayout:
            orientation: 'horizontal'
            MDLabel:
                id: current_song_label
                text: "Select a track"
                theme_text_color: "Primary"
                bold: True
            MDLabel:
                text: "Mister-Flasheur dj Émmato on the beat"
                theme_text_color: "Secondary"
                font_style: "Caption"
                halign: "right"

        MDBoxLayout:
            orientation: 'horizontal'
            adaptive_height: True
            spacing: "20dp"
            pos_hint: {"center_x": .5}
            MDIconButton:
                icon: "skip-previous"
                icon_size: "40dp"
            MDIconButton:
                id: play_btn
                icon: "play-circle"
                icon_size: "60dp"
                on_release: app.toggle_play()
            MDIconButton:
                icon: "skip-next"
                icon_size: "40dp"

<Tab>:
    MDLabel:
        text: ""
'''

class Tab(FloatLayout, MDTabsBase):
    pass

class MusicApp(MDApp):
    sound = None
    music_files = []

    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.ui = Builder.load_string(KV)
        for name in ["ARTISTS", "ALBUMS", "PLAYLISTS"]:
            self.ui.ids.tabs.add_widget(Tab(title=name))
        return self.ui

    def on_start(self):
        # Handle Android runtime permissions
        if platform == "android":
            from android.permissions import request_permissions, Permission
            request_permissions([
                Permission.READ_EXTERNAL_STORAGE,
                Permission.WRITE_EXTERNAL_STORAGE,
                Permission.READ_MEDIA_AUDIO,
                Permission.RECORD_AUDIO
            ], self.permission_callback)
        else:
            self.scan_music()

    def permission_callback(self, permissions, grants):
        if all(grants):
            self.scan_music()

    def scan_music(self):
        # Scan directories for music files
        paths = ["/storage/emulated/0/Music", "/storage/emulated/0/Download"]
        self.ui.ids.song_list.clear_widgets()
        
        for path in paths:
            if os.path.exists(path):
                for file in os.listdir(path):
                    if file.lower().endswith(SUPPORTED_FORMATS):
                        full_path = os.path.join(path, file)
                        self.music_files.append(full_path)
                        item = TwoLineListItem(
                            text=file,
                            secondary_text=f"Format: {file.split('.')[-1].upper()}",
                            on_release=lambda x, p=full_path, t=file: self.play_music(p, t)
                        )
                        self.ui.ids.song_list.add_widget(item)

    def play_music(self, path, title):
        if self.sound:
            self.sound.stop()
            self.sound.unload()
        
        self.sound = SoundLoader.load(path)
        if self.sound:
            self.ui.ids.current_song_label.text = title
            self.ui.ids.play_btn.icon = "pause-circle"
            self.sound.play()
            Clock.schedule_once(self.set_max_progress, 0.5)
            Clock.schedule_interval(self.update_progress, 1)

    def set_max_progress(self, dt):
        if self.sound:
            self.ui.ids.progress_bar.max = self.sound.length if self.sound.length > 0 else 100

    def toggle_play(self):
        if self.sound:
            if self.sound.state == 'play':
                self.sound.stop()
                self.ui.ids.play_btn.icon = "play-circle"
            else:
                self.sound.play()
                self.ui.ids.play_btn.icon = "pause-circle"

    def update_progress(self, dt):
        if self.sound and self.sound.state == 'play':
            pos = self.sound.get_pos()
            if pos:
                self.ui.ids.progress_bar.value = pos

    def seek_music(self, value):
        if self.sound:
            self.sound.seek(value)

    def on_tab_switch(self, *args):
        pass

    def voice_command(self):
        print("AI is listening for your command...")

    def humming_search(self):
        print("Humming search activated...")

if __name__ == "__main__":
    MusicApp().run()
