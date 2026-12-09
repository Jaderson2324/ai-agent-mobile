from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class JarvisApp(App):
    def build(self):
        self.layout = BoxLayout(orientation='vertical', padding=10, spacing=10)
        self.input = TextInput(hint_text='O que vamos fazer hoje?', multiline=False)
        self.button = Button(text='Executar', on_press=self.processar)
        self.output = Label(text='Aguardando comando...')

        self.layout.add_widget(self.input)
        self.layout.add_widget(self.button)
        self.layout.add_widget(self.output)
        return self.layout

    def processar(self, instance):
        comando = self.input.text
        # Aqui vamos integrar com o agente que criamos antes
        self.output.text = f"Agente processando: {comando}"

if __name__ == '__main__':
    JarvisApp().run()
