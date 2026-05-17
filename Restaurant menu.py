def adding_item(menu,item):
    menu.append(item)

def removing_item(menu,item):
    if item in menu:
        menu.remove(item)
    else:
        print("Item not found in the menu.")

def checking_item(menu,item):
    if item in menu:
        return f"{item} is in the menu."
    else:
        return f"{item} is not in the menu."