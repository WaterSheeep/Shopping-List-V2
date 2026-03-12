import flet as ft
from typing import Optional

Demo_item = {"Id_1":{
                "name":"example",
                "favorite":False,
                "hated":False,
                "image_src":"../assets/demo.jpg",
                "market":{"market1":{"price":4.99,"location":"isle 5"},
                          "market2":{"price":9.99,"location":"isle 10"}
                        },
                "description":"This is an example item."}}


""""
#TODO: add favorite and hated functionality
       add edit item functionality
"""

class Item(ft.Container):
    def __init__(self, app, page, item_id: Optional[str] = None, qty: Optional[int] = None, market: Optional[str] = None,):
        super().__init__()
        self.app = app
        self.page: ft.Page = page
        self.market_list = self.app.memory.get("markets", {}) if self.app else {"MId1":"market1","MId2":"market2","MId3":"market3"}
        self.qty = qty if qty is not None else 0
        self.item_id = item_id
        if self.item_id is None:
            self.item_data = {"name": "Unnamed Item", "image_src": "path/to/default_image.jpg", "market": {"market1":{"price": 0,"location": "Unknown"}}, "description": "No description yet."}
        else:
            self.item_data = self.app.memory.get("items", {}).get(self.item_id, Demo_item.get(self.item_id, {})) if self.app else Demo_item.get(self.item_id, {})
        self.name = self.item_data.get("name", "Unnamed Item")
        self.image_src = self.item_data.get("image_src", "path/to/default_image.jpg")
        self.market = self.item_data.get("market", {})
        self.description = self.item_data.get("description", "No description available.")

        self.market_name = ft.Dropdown(
            options=[ft.DropdownOption(text=market_name) for market_name in self.market_list.values()],
            hint_text="Select a market",
            value=self.market if self.market in self.market_list.values() else None,
            width=150,
            text_size=12,
            on_change=self.chage_market
        )
        self.elements = ft.Row(
                controls=[
                    ft.Image(src=self.image_src, width=100, height=100),
                    ft.Column(
                        [
                        ft.Text(self.name, weight=ft.FontWeight.BOLD, size=18),
                        self.market_name,
                        ]
                    ),
                    ft.Column(
                        controls=[
                            ft.Row(
                                controls=[
                                    ft.IconButton(icon=ft.Icons.REMOVE, icon_size=16, data=["remove", self.item_id], on_click=self.qty_change, ),
                                    ft.Text(str(self.qty) if self.qty is not None else "0", width=30, text_align=ft.TextAlign.CENTER),
                                    ft.IconButton(icon=ft.Icons.ADD, icon_size=16, data=["add", self.item_id], on_click=self.qty_change , ),
                                ],
                                alignment=ft.MainAxisAlignment.END
                            ),
                            ft.Text(f"price: {self.item_data['market'].get('market1', {}).get('price', 0)}", italic=True, size=12),
                            ft.Text(f"location: {self.item_data['market'].get('market1', {}).get('location', 'Unknown')}", italic=True, size=12),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    ),
                    ft.Column(
                        controls=[ft.IconButton(icon=ft.Icons.DELETE, icon_size=16, data=self.item_id, on_click=lambda e: self.app.delete_item(e.control.data) if self.app else None)],
                    )
                ],
                alignment=ft.MainAxisAlignment.START,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
        )
        self.content = self.elements
        self.width = self.page.width - 50 # type: ignore
        self.height = 100
        self.margin = ft.margin.only(bottom=5)
        self.padding = 5
        self.border_radius = 5
        self.bgcolor = ft.Colors.PRIMARY_CONTAINER
        self.border = ft.border.all(1, ft.Colors.OUTLINE)

    
    def chage_market(self,e: ft.ControlEvent):
        selected_market = e.control.value
        self.market = selected_market
        self.elements.controls[2].controls[1].value = f"price: {self.item_data['market'].get(selected_market, {}).get('price', 0)}" # type: ignore
        self.elements.controls[2].controls[2].value = f"location: {self.item_data['market'].get(selected_market, {}).get('location', 'Unknown')}" # type: ignore
        self.page.update()

    def qty_change(self,e: ft.ControlEvent):
        if e.control.data[0] == "add":
            self.qty += 1
        elif e.control.data[0] == "remove" and self.qty > 0:
            self.qty -= 1
        self.elements.controls[2].controls[0].controls[1].value = str(self.qty) # type: ignore
        for i, item_ in enumerate(self.app.memory.get("lists", {}).get(self.app.current_list_id, {}).get("items", [])):
            if item_[0] == self.item_id:
                self.app.memory["lists"][self.app.current_list_id]["items"][i][1] = str(self.qty)
                break
        self.page.update()

class Item_card(ft.Column):
    def __init__(self, app, page, item_id: Optional[str] = None, qty: Optional[int] = None, market: Optional[str] = None,):
        super().__init__()
        self.app = app
        self.page: ft.Page = page
        self.item_id = item_id
        self.qty = qty
        self.market = market
        self.tabs_content = [
            ft.Column(
                controls=[
                      
                ]
            ),
            ft.Column(),
            ft.Column()
        ]
        self.tabs = ft.Tabs(
            selected_index=0,
            tabs=[
                ft.Tab(text="Details", icon=ft.Icons.INFO, content=self.tabs_content[0]),
                ft.Tab(text="Notes", icon=ft.Icons.NOTE, content=self.tabs_content[1]),
                ft.Tab(text="History", icon=ft.Icons.HISTORY, content=self.tabs_content[2]),
            ],
            expand=True,
        )
        self.controls = [self.tabs]



class All_items_list(ft.Column):
    def __init__(self, app, page):
        super().__init__()
        self.app = app
        self.page: ft.Page = page
        self.memory = self.app.memory 
        self.elements = ft.Column(
                controls=[
                    ft.SearchBar(width=300, bar_hint_text="Search items...", on_change=self.search_items),
                    ft.Divider(),
                    ft.Column(
                        controls=[
                            Item(app=self.app, page=self.page, item_id=item_id) for item_id in self.memory.get("items", {}).keys()
                        ]
                    )
                ]
            )
        self.controls = [self.elements]
        self.width = self.page.width - 50 # type: ignore
        self.height = self.page.height - 100 # type: ignore
        self.padding = 10
        self.scroll = ft.ScrollMode.AUTO
    def search_items(self,e: ft.ControlEvent):
        search_query = e.control.value.lower()
        filtered_items = [item_id for item_id, item_data in self.memory.get("items", {}).items() if search_query in item_data.get("name", "").lower()]
        self.elements.controls[2].controls = [Item(app=self.app, page=self.page, item_id=item_id) for item_id in filtered_items]
        self.page.update()
# def main(page):
#     app = Item_card( None, page, item_id="Id_1", market="market1", qty=2)
#     page.add(app)
#     page.update()
# ft.app(target=main)