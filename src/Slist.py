import flet as ft
from typing import Optional
import item

"""
This will be the list class with all the items in it
and also have the class for list container for the list of lists
"""


class Slist(ft.Column):
    def __init__(self, app, page, list_id: Optional[str] = None):
        super().__init__()
        self.app = app
        self.page: ft.Page = page
        self.list_id = list_id
        self.slist = self.app.memory.get("lists", {}).get(self.list_id, {}) if self.list_id else {}
        self.add_item_button = ft.IconButton(
            icon=ft.Icons.ADD,
            tooltip="Add Item",
            on_click=self.add_item,
        )
        self.controls = []

    def craft(self,e):
        if self.slist:
            for item_ in self.slist["items"]:
                self.controls.append(item.Item(self.app, self.page, item_id=item_[0], qty=item_[1], market=self.slist["market"]))
        else:
            self.controls.append(ft.Text("No items in this list."))
        self.controls.append(self.add_item_button)
        self.page.update()
    
    def add_item(self,e):
        def save_item(e):
            self.page.close(dialog)
            self.page.update()
        dialog = ft.AlertDialog(
            title=ft.Text("Add Item"),
            content=ft.Column(),
            actions=[
                ft.TextButton("Save", on_click=save_item),
                ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, 'open', False) or self.page.update()),
            ],
        )
        self.page.open(dialog)
        self.page.update()

class Slist_container(ft.Container):
    def __init__(self, app, page, list_id: Optional[str] = None):
        super().__init__()
        self.app = app
        self.page: ft.Page = page
        self.total_price = 0.0
        if list_id:
            self.list_id = list_id
            for item_ in self.app.memory.get("lists", {}).get(self.list_id, {}).get("items", []):
                item_data = self.app.memory.get("items", {}).get(item_[0], item.Demo_item.get(item_[0], {}))
                market = self.app.memory.get("lists", {}).get(self.list_id, {}).get("market", "")
                market_info = item_data.get("market", {}).get(self.app.memory.get("markets", {}).get(market, ""), {})
                price = market_info.get("price", 0.0)
                qty = int(item_[1]) if item_[1].isdigit() else 0
                self.total_price += price * qty
        else:
            # Generate a new unique list ID
            existing_ids = self.app.memory.get("lists", {}).keys()
            new_id_num = 1
            while f"L_Id_{new_id_num}" in existing_ids:
                new_id_num += 1
            self.list_id = f"L_Id_{new_id_num}"
            # Initialize the new list in memory
            self.app.memory.setdefault("lists", {})[self.list_id] = {"listname": "Unnamed List", "items": [], "market": ""}
        self.list_name = self.app.memory.get("lists", {}).get(self.list_id, {}).get("listname", "Unnamed List") if list_id else "Unnamed List"
        self.name = ft.Text(self.list_name, size=20, weight=ft.FontWeight.BOLD)
        self.elements = ft.Column(
                controls=[
                    ft.Row(
                        controls=[
                            self.name,
                            ft.PopupMenuButton(
                                icon=ft.Icons.MORE_VERT,
                                items=[
                                    ft.PopupMenuItem(text="Edit", on_click=self.edit_list_name),
                                    ft.PopupMenuItem(text="Delete", on_click=self.delete_list),
                                ],
                            )
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    ),
                    ft.Divider(),
                    ft.Column(
                        controls=[
                            ft.Text(f"{self.app.memory['markets'].get(self.app.memory['lists'].get(self.list_id, {}).get('market', ''), 'No market selected')}") if self.list_id else ft.Text("No market selected"),
                            ft.Text(f"{len(self.app.memory['lists'].get(self.list_id, {}).get('items', []))} items") if self.list_id else ft.Text("0 items"),
                            ft.Text(f"Total Price: ${self.total_price:.2f}") if self.list_id else ft.Text("Total Price: $0.00"),
                        ]
                    )
                ]
            )
        self.content = self.elements
        self.on_click = self.app.open_list if list_id else None
        self.data = self.list_id
        self.padding = 10   
        self.margin = 10
        self.border_radius = 10
        self.width = self.page.width/3  # type: ignore
        self.height = 200
        self.bgcolor = ft.Colors.PRIMARY_CONTAINER
        self.border = ft.border.all(1, ft.Colors.OUTLINE)

    def edit_list_name(self,e):
        def save_name(e):
            new_name = name_field.value.strip() # type: ignore
            if new_name:
                self.list_name = new_name
                self.name.value = new_name
                self.app.memory["lists"][self.list_id]["listname"] = new_name
                self.page.update()
            self.page.close(dialog)
            self.page.update()

        name_field = ft.TextField(value=self.list_name, label="List Name")
        dialog = ft.AlertDialog(
            title=ft.Text("Edit List Name"),
            content=name_field,
            actions=[
                ft.TextButton("Save", on_click=save_name),
                ft.TextButton("Cancel", on_click=lambda e: setattr(dialog, 'open', False) or self.page.update()),
            ],
        )

        self.page.open(dialog)
        self.page.update()

    def delete_list(self,e):
        def confirm_delete(e):
            if self.list_id in self.app.memory.get("lists", {}):
                self.app.delete_list(self.list_id)
            self.app.page.close(dialog)
            self.app.page.update()
        def cancel_delete(e):
            self.app.page.close(dialog)
            self.app.page.update()
        dialog = ft.AlertDialog(
            title=ft.Text("Delete List"),
            content=ft.Text(f"Are you sure you want to delete the list '{self.list_name}'?"),
            actions=[
                ft.TextButton("Delete", on_click=confirm_delete),
                ft.TextButton("Cancel", on_click=cancel_delete),
            ],
        )

        self.page.open(dialog)
        self.page.update()
        
# if __name__ == "__main__":
#     def main(page: ft.Page):
#         app = Slist(None, page, list_id="L_Id_1")
#         page.add(app)
#         app.craft(None)
#         page.update()
# ft.app(target=main)