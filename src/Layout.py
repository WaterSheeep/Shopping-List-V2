import flet as ft

class Layout(ft.Column):
    def __init__(self, app, page, Text:dict):
        super().__init__()
        self.Text = Text
        self.app = app
        self.page:ft.Page = page
        self.nav_bar_dest = [
            ft.NavigationBarDestination(icon=ft.Icons.HOME, label=self.Text["layout"]["NavigationBarDestination"]["label"]["home"]),
            ft.NavigationBarDestination(icon=ft.Icons.ADD, label=self.Text["layout"]["NavigationBarDestination"]["label"]["add"]),
            ft.NavigationBarDestination(icon=ft.Icons.FAVORITE, label=self.Text["layout"]["NavigationBarDestination"]["label"]["fav"]),
            ft.NavigationBarDestination(icon=ft.Icons.BLOCK, label=self.Text["layout"]["NavigationBarDestination"]["label"]["hated"]),
            ft.NavigationBarDestination(icon=ft.Icons.ACCOUNT_CIRCLE, label=self.Text["layout"]["NavigationBarDestination"]["label"]["profile"]),
        ]
        self.nav_bar = ft.NavigationBar(
            selected_index=0,
            destinations=self.nav_bar_dest,
            on_change=self.nav_bar_change,
            height=60,
            shadow_color=ft.Colors.BLACK,
            elevation=5,
            width=self.app.page.width,
            bgcolor=ft.Colors.with_opacity(0.5, ft.Colors.PRIMARY),
        )
        self.actv_row = ft.Row(
            height=self.app.page.height-150 ,
            # height=700,
            width=self.app.page.width ,
            wrap=True,
            scroll=ft.ScrollMode.AUTO,
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            controls=[],
        )
        self._nav_bar: ft.Control = self.nav_bar
        self._actv_row: ft.Control = self.actv_row
        self.controls = [self.actv_rowf, self.nav_barf]

    @property
    def nav_barf(self):
        return self._nav_bar
    @property
    def actv_rowf(self):
        return self._actv_row
    
    def nav_bar_change(self, e: ft.ControlEvent):
        self.app.set_actv(e)
        self.page.update()

    # def on_resize(self, e: ft.ControlEvent):
    #     self.nav_bar.width = self.page.width - 50
    #     self.actv_col.width = self.page.width - 50
    #     self.actv_col.height = self.page.height - self.nav_bar.height - 20