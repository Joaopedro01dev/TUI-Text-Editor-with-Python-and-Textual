from textual.app import App, ComposeResult
from textual.containers import Grid
from textual.screen import ModalScreen
from textual.binding import Binding
from textual.widgets import Button, Header, TextArea, Footer, Input, Label

class FileDialogModal(ModalScreen[str]):

    CSS = """
    FileDialogModal {
        align: center middle;
        background: rgba(15, 23, 42, 0.7);
    }

    #dialog {
        grid-size: 2 3;
        grid-gutter: 1 2;
        grid-rows: auto auto 3;
        padding: 1 2;
        width: 60;
        height: 18;
        border: thick $primary;
        background: $surface;
    }

    #dialog-title {
        column-span: 2;
        text-align: center;
        text-style: bold;
    }

    #file-input {
        column-span: 2;
    }

    Button {
        width: 100%;
    }
    """

    def __init__(self, title: str,  default_value: str = "") -> None:
        super().__init__()
        self.dialog_title = title
        self.default_value = default_value

    def compose(self):
        with Grid(id="dialog"):
            yield Label(self.dialog_title, id="dialog-title")
            yield Input(placeholder="Caminho do arquivo (ex: notas.txt)", value=self.default_value, id="file-input")
            yield Button("Confirmar", variant="primary", id="btn-ok")
            yield Button("Cancelar", variant="error", id="btn-calcel")

    def on_mount(self) -> None:
        self.query_one(Input).focus()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-ok":
            self._confirm()
        else:
            self.dismiss(None)

    def on_input_submitted(self, event: Input.Submitted) -> None:
        self._confirm()    

    def _confirm(self) -> None:
        caminho = self.query_one(Input).value.strip()

        if caminho:
            self.dismiss(caminho)
        else:
            self.dismiss(None)


class ConfirmQuitModal(ModalScreen[bool]):
    CSS = """
    ConfirmQuitModal {
        align: center middle;
        background: rgba(15, 23, 42, 0.7);
    }

    #quit-dialog {
        grid-size: 2 2;
        grid-gutter: 1 2;
        grid-rows: auto 3;
        padding: 1 2;
        width: 50;
        height: 14;
        border: thick $error;
        background: $surface;
    }

    #quit-title {
        column-span: 2;
        text-align: center;
        text-style: bold;
    }

    Button {
        width: 100%;
    }
    """

    def compose(self) -> ComposeResult:
        with Grid(id="quit-dialog"):
            yield Label("Existem alterações não salvas!\nDeseja realmente sair?", id="quit-title")
            yield Button("Sair sem Salvar", variant="error", id="btn-yes")
            yield Button("Cancelar", variant="primary", id="btn-no")

    def on_button_pressed(self, event: Button.Pressed) -> None:
        if event.button.id == "btn-yes":
            self.dismiss(True)
        else:
            self.dismiss(False)


class MyEditorApp(App):
    TITLE = "Editor TUI"
    SUBTITLE = "Novo Arquivo"

    caminho_arquivo: str | None = None

    editado: bool = False

    BINDINGS = [
        ("ctrl+q", "quit", "Sair"),
        ("ctrl+s", "salvar", "Salvar"),
        Binding("ctrl+d", "salvar_como", "Salvar Como", priority=True),
        ("ctrl+o", "open", "Abrir"),
        Binding("ctrl+l", "limpar", "Limpar", priority=True),
    ]

    CSS = """
    Screen {
        background: #0f172a;
    }

    TextArea {
        width: 1fr;
        height: 1fr;
        border: round #6366f1;
        margin: 1 2;    
    }
    """

    def on_mount(self) -> None:
        self.query_one(TextArea).focus()
        self.atualizar_header()

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True)
        yield TextArea("Digite seu texto aqui...", id="editor-principal")
        yield Footer()

    def atualizar_header(self) -> None:
        asterisco = " *" if self.editado else ""

        if self.caminho_arquivo:
            self.sub_title = f"{self.caminho_arquivo}{asterisco}"
        else:
            self.sub_title = f"Novo Arquivo{asterisco}"

    def salvar_conteudo(self, caminho: str) -> bool:
        text_area = self.query_one(TextArea)
        conteudo = text_area.text

        try:
            with open(caminho, "w", encoding="utf-8") as file:
                file.write(conteudo)

            self.caminho_arquivo = caminho
            self.editado = False
            self.atualizar_header()
            self.notify(f"Salvo em '{caminho}'", title="Sucesso")

            return True

        except Exception as e:
            self.notify(f"Erro ao salvar o arquivo: {e}", title="Erro ao Salvar", severity="error")

            return False

    def action_salvar(self) -> None:
        if self.caminho_arquivo:
            self.salvar_conteudo(self.caminho_arquivo)
        else:
            self.action_salvar_como()

    def action_salvar_como(self) -> None:
        valor_padrao = self.caminho_arquivo if self.caminho_arquivo else "novo_arquivo.txt"

        def callback_salvar_como(caminho: str | None) -> None:
            if caminho:
                self.salvar_conteudo(caminho)

        self.push_screen(
            FileDialogModal("Digite o caminho para Salvar Como:", default_value=valor_padrao),
            callback_salvar_como
        )

    def action_open(self) -> None:

        def callback_abrir(caminho: str | None) -> None:
            if not caminho:
                return

            try:
                with open(caminho, "r", encoding="utf-8") as file:
                    conteudo = file.read()

                text_area = self.query_one(TextArea)    
                text_area.text = conteudo

                self.caminho_arquivo = caminho
                self.editado = False
                self.atualizar_header()
                self.notify(f"{caminho} aberto com sucesso!", title="Sucesso")

            except FileNotFoundError:
                self.notify(f"{caminho} não encontrado.", title="Erro ao abrir", severity="error")

            except Exception as e:
                self.notify(f"Falha ao ler o arquivo: {e}", title="Erro ao abrir", severity="error")

        self.push_screen(FileDialogModal("Digite o caminho do arquivo para Abrir:"), callback_abrir)

    def action_limpar(self) -> None:
        text_area = self.query_one(TextArea)
        text_area.text = ""
        self.notify("Área de texto limpa!")

    def action_quit(self) -> None:
        if self.editado:
            def callback_sair(confirmado: bool | None) -> None:
                if confirmado:
                    self.exit()

            self.push_screen(ConfirmQuitModal(), callback_sair)
        else:
            self.exit()

    def on_text_area_changed(self, event: TextArea.Changed) -> None:
        if not self.editado:
            self.editado = True
            self.atualizar_header()

if __name__ == "__main__":
    app = MyEditorApp()
    app.run()