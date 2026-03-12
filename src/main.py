import flet as ft
import json
import os

import item 
import Layout
import Slist

from typing import Optional

Str = {"en":{
    "main":{},
    "item":{},
    "layout":{
        "NavigationBarDestination":{
            "label":{"home":"My lists", "add":"Add", "fav":"Favorites", "hated":"Hated", "profile":"Profile"}
        },
    }
}}

_item = {"Id_1":{"name":"example",
                "favorite":False,
                "hated":False,
                "image_src":"path/to/image.jpg",
                "market":{
                    "market1":{"price":9.99,"location":"isle 5"},
                    "market2":{"price":14.99,"location":"isle 10"}
                    },
                "description":"This is an example item."
                },
            "Id_2":{"name":"example2",
                "favorite":False,
                "hated":False,
                "image_src":"path/to/image2.jpg",
                "market":{
                    "market1":{"price":19.99,"location":"isle 5"},
                    "market2":{"price":24.99,"location":"isle 10"}
                    },
                "description":"This is another example item."
                }
            }

list_ = {"Id_1":{"listname":"demo","items":[["Id","qty"],],"market":"MId1"}}
# memory = {
#     "items":{"Id_1":{"name":"example",
#                 "favorite":False,
#                 "hated":False,
#                 "image_src":"path/to/image.jpg",
#                 "market":{
#                     "market1":{"price":9.99,"location":"isle 5"},
#                     "market2":{"price":14.99,"location":"isle 10"}
#                     },
#                 "description":"This is an example item."
#                 },
#             "Id_2":{"name":"example2",
#                 "favorite":False,
#                 "hated":False,
#                 "image_src":"path/to/image2.jpg",
#                 "market":{
#                     "market1":{"price":19.99,"location":"isle 5"},
#                     "market2":{"price":24.99,"location":"isle 10"}
#                     },
#                 "description":"This is another example item."
#                 }},
#     "lists":{"L_Id_1":{"listname":"demo","items":[["Id_1","3"],["Id_2","5"]],"market":"MId1"},
#             },
#     "markets":{"MId1":"market1","MId2":"market2","MId3":"market3"}
# }

script_dir = os.path.dirname(os.path.abspath(__file__))
json_path = os.path.join(script_dir, "sample.json")

with open(json_path, "r") as memory_file:
    memory = json.load(memory_file)

class SLapp(Layout.Layout):
    def __init__(self, page: ft.Page):
        super().__init__(self, page, Str["en"])
        self.memory = memory
        self.page: ft.Page = page
        self.appbar_elements = [
            ft.PopupMenuItem(text="Settings"),
            ft.PopupMenuItem(),
            ft.PopupMenuItem(text="Help"),
            ft.PopupMenuItem(),
            ft.PopupMenuItem(text="Logout"),
        ]
        self.appbar = ft.AppBar(
            title=ft.Text("SLapp"),
            center_title=True,
            bgcolor=ft.Colors.SECONDARY_CONTAINER, 
            actions=[
                ft.Container(
                    content=ft.PopupMenuButton(
                        icon=ft.Icons.MORE_VERT,
                        items=self.appbar_elements,
                    ),
                    margin=10,
                    height=40, width=40,
                )
            ],
        )
        self.page.appbar = self.appbar
        self.current_list_id: Optional[str] = None
        self.add_item_button = ft.Container(
            content=ft.ElevatedButton(
                text="Add Item",
                icon=ft.Icons.ADD,
                on_click=self.add_item,
                style=ft.ButtonStyle(
                    # padding=ft.Padding(10, 10, 10, 10),
                    shape=ft.RoundedRectangleBorder(radius=10),
                    # bgcolor={"": ft.Colors.PRIMARY}, # type: ignore
                    # color={"": ft.Colors.ON_PRIMARY}, # type: ignore
                    # overlay_color={"hovered": ft.Colors.PRIMARY_CONTAINER},
                ),
            ),
            padding=10,
            margin=10,
            border_radius=10,
            width=self.page.width/3, # type: ignore
            height=200,
            bgcolor=ft.Colors.PRIMARY_CONTAINER,
        )
        self.add_list_button = ft.Container(
            content=ft.ElevatedButton(
                text="Add New List",
                icon=ft.Icons.ADD,
                on_click=self.add_list,
                style=ft.ButtonStyle(
                    # padding=ft.Padding(10, 10, 10, 10),
                    shape=ft.RoundedRectangleBorder(radius=10),
                    # bgcolor={"": ft.Colors.PRIMARY}, # type: ignore
                    # color={"": ft.Colors.ON_PRIMARY}, # type: ignore
                    # overlay_color={"hovered": ft.Colors.PRIMARY_CONTAINER},
                ),
            ),
            padding=10,
            margin=10,
            border_radius=10,
            width=self.page.width/3, # type: ignore
            height=200,
            bgcolor=ft.Colors.PRIMARY_CONTAINER,
        )
        self.add_favorite_button = ft.Container(
            content=ft.ElevatedButton(
                text="Add Favorite",
                icon=ft.Icons.FAVORITE,
                on_click=self.open_all_items,
            )
        )
        self.actv_row.controls = []
        self.height = self.page.height
        self.width = self.page.width

    def set_actv(self,e):
        self.actv_row.controls.clear()
        if self.nav_bar.selected_index == 0:
            self.actv_row.controls.append(self.add_list_button)
            for list_id in self.memory.get("lists", {}):
                self.actv_row.controls.append(Slist.Slist_container(self, self.page, list_id=list_id))
            self.page.update()
        elif self.nav_bar.selected_index == 1:
            self.actv_row.controls.append(self.add_item_button)
            self.page.update()
        elif self.nav_bar.selected_index == 2:
            self.actv_row.controls.append(ft.Text("Favorites"))
            self.page.update()
        elif self.nav_bar.selected_index == 3:
            self.actv_row.controls.append(ft.Text("Hated"))
            self.page.update()

    def add_item(self,e):
        if self.nav_bar.selected_index == 0:
            def close_dialog(e):
                # self.actv_row.controls.append(item.Item(self, self.page, item_id="Id_1", market="market1", qty=0))

                self.page.close(dialog)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text("Add Item"),
                content=ft.Column(
                    controls=[
                        item.All_items_list(self, self.page)
                    ]
                ),
                actions=[
                    ft.TextButton("add", on_click=close_dialog),
                    ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, 'open', False) or self.page.update()),
                ],
            )

            self.page.open(dialog)
            self.page.update()

        if self.nav_bar.selected_index == 1:
            def close_dialog(e):
                self.actv_row.controls.append(item.Item(self, self.page, qty=0))
                self.memory["items"].update({"Id_new":{"name":"new item",
                                            "favorite":False,
                                            "hated":False,
                                            "image_src":"path/to/image.jpg",
                                            "market":{},
                }})
                self.page.close(dialog)
                self.page.update()
            dialog = ft.AlertDialog(
                title=ft.Text("Add Item"),
                content=ft.Column(
                    controls=[
                        
                        ]
                ),
                actions=[
                    ft.TextButton("add", on_click=close_dialog),
                    ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, 'open', False) or self.page.update()),
                ],
            )
            self.page.open(dialog)
            self.page.update()

    def open_all_items(self,e):
        def close_dialog(e):
            self.page.close(dialog)
            self.page.update()
        dialog = ft.AlertDialog(
            title=ft.Text("All Items"),
            content=ft.Column(
                controls=[
                    item.All_items_list(self, self.page)
                ]
            ),
            actions=[
                ft.TextButton("Close", on_click=close_dialog),
            ],
        )
        self.page.open(dialog)
        self.page.update()

    def add_list(self,e):
        if self.nav_bar.selected_index == 0:
            self.actv_row.controls.append(Slist.Slist_container(self, self.page, list_id=None))
            self.set_actv(None)
            self.page.update()

    def delete_list(self, list_id):
        if list_id in self.memory.get("lists", {}):
            del self.memory["lists"][list_id]
            self.set_actv(None)
            self.page.update()
    
    def delete_item(self, item_id):
        if item_id in self.memory.get("items", {}):
            del self.memory["items"][item_id]
            self.set_actv(None)
            self.page.update()
        
    def open_list(self,e):
        _list_id = e.control.data if e.control else None
        self.current_list_id = _list_id
        if _list_id in self.memory.get("lists", {}):
            self.actv_row.controls.clear()
            self.actv_row.controls.append(ft.ElevatedButton("Back", icon=ft.Icons.ARROW_BACK, on_click=lambda e: self.set_actv(e)))
            self.actv_row.controls.append(ft.ElevatedButton("Add Item", icon=ft.Icons.ADD, on_click=self.add_item))
            for item_ in self.memory.get("lists", {}).get(_list_id, {}).get("items", []):
                self.actv_row.controls.append(item.Item(self, self.page, item_id=item_[0], market=self.memory.get("lists", {}).get(_list_id, {}).get("market", ""), qty=int(item_[1]) if item_[1].isdigit() else 0))
            self.page.update()



if __name__ == "__main__":
    def main(page: ft.Page):
        app = SLapp(page)
        page.title = "SLapp"
        page.theme_mode = ft.ThemeMode.DARK
        page.theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE)
        page.dark_theme = ft.Theme(color_scheme_seed=ft.Colors.BLUE)
        page.theme.system_overlay_style.system_navigation_bar_color = ft.Colors.with_opacity(0.0, ft.Colors.PRIMARY)
        page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
        page.vertical_alignment = ft.MainAxisAlignment.START
        app = SLapp(page)
        page.add(app)
        page.update()
    ft.app(target=main)