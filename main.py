from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label

class JarvisApp(App):
    def build(self):
        self.title = 'Jarvis AI'
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)

        self.output = Label(text='Jarvis Online - Sem Filtros', size_hint=(1, 0.6))
        self.input = TextInput(hint_text='Digite um comando ou conversa...', multiline=False, size_hint=(1, 0.2))
        self.button = Button(text='Enviar', size_hint=(1, 0.2), on_press=self.processar_comando)

        self.layout.add_widget(self.output)
        self.layout.add_widget(self.input)
        self.layout.add_widget(self.button)
        return self.layout

    def processar_comando(self, instance):
        comando = self.input.text.lower()
        if not comando:
            return

        # Lógica central do agente (Agirá como um assistente autônomo)
        if "fazer" in comando or "executar" in comando:
            resposta = f"Iniciando tarefa de ação: {comando}..."
        else:
            resposta = f"Análise direta: '{comando}' recebido. Estou processando sem filtros."

        self.output.text = resposta
        self.input.text = ""

if __name__ == '__main__':
    JarvisApp().run()
