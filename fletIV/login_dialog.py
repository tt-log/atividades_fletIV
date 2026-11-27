
import flet as ft


def main(page: ft.Page):
    page.title = "Login"

    def fechar_dialogo(e):
        msg.open = False
        page.update()

    msg = ft.AlertDialog(
        title=ft.Text("Mensagem do sistema"),
        content=ft.Text("Para continuar, digite login e senha"),
        actions=[
            ft.TextButton("OK", on_click=fechar_dialogo)
        ],
        open=False,
    )

    txt_senha = ft.TextField(
        label="Palavra-passe",
        password=True,
        can_reveal_password=True,
    )

    bt_entrar = ft.Button(
        content="ENTRAR",
        margin=ft.Margin.only(top=30),
        on_click=lambda a: page.show_dialog(msg),
    )

    page.add(
        ft.Container(
            bgcolor=ft.Colors.AMBER_200,
            padding=20,
            content=ft.Column(
                controls=[
                    txt_senha,
                    bt_entrar,
                ]
            ),
        )
    )


if __name__ == "__main__":
    ft.run(main)

