from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.025, 0.035, 0.07, 1)

class SaidAI(App):
    def build(self):
        root = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text="SAID AI",
            font_size=32,
            color=(0.1, 0.55, 1, 1),
            size_hint_y=None,
            height=65
        )
        root.add_widget(title)

        self.chat = Label(
            text="Привет! Я SAID AI 💙\nТвой личный ИИ-ассистент.",
            font_size=18,
            color=(1, 1, 1, 1)
        )
        root.add_widget(self.chat)

        self.message = TextInput(
            hint_text="Напиши сообщение...",
            multiline=False,
            size_hint_y=None,
            height=55
        )
        root.add_widget(self.message)

        send = Button(
            text="ОТПРАВИТЬ",
            size_hint_y=None,
            height=55,
            background_color=(0.05, 0.3, 0.9, 1)
        )
        send.bind(on_press=self.send_message)
        root.add_widget(send)

        return root

    def send_message(self, instance):
        question = self.message.text.strip()
        if question:
            self.chat.text = "Ты: " + question + "\n\nSAID AI: Пока подключаем мой интеллект 💙"
            self.message.text = ""

SaidAI().run()
