
item = {"Id_1":{"name":"example",
                "favorite":False,
                "hated":False,
                "image_src":"path/to/image.jpg",
                "market":{
                    "market1":{"price":9.99,"location":"isle 5"},
                    "market2":{"price":14.99,"location":"isle 10"}
                    },
                "description":"This is an example item."}
                }

list_ = {"Id_1":{"listname":"demo","items":[["Id","qty"],],"market":"MId1"}}
memory = {
    "items":{},
    "lists":{"L_Id_1":{"listname":"demo","items":[["Id_1","3"],],"market":"MId1"}},
    "markets":{"MId1":"market1","MId2":"market2","MId3":"market3"}
}


print(memory.get("lists", {}).get("L_Id_1", {}).get("items", []))