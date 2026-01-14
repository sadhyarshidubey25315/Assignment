# PROBLEM 2: PACKING CLOTHES IN A SUITCASE WHILE TRAVELLING

def pack_suitcase(items_list):
    # Step 1: Create empty lists to store items based on their type/priority
    heavy_items = []       # heavy items like shoes, jeans (go at bottom)
    medium_items = []      # normal clothes like t-shirts, shirts (go in middle)
    delicate_items = []    # delicate clothes like formal shirts (go on top)
    small_items = []       # small items like socks, innerwear (fill gaps)
    important_items = []   # items needed quickly like charger, toiletries (top/side)

    # Step 2: Separate items into different groups
    for item in items_list:

        # If the item is heavy, store it in heavy_items list
        if item in ["shoes", "jeans", "jacket"]:
            heavy_items.append(item)

        # If the item is delicate, store it in delicate_items list
        elif item in ["formal_shirt", "dress"]:
            delicate_items.append(item)

        # If the item is small, store it in small_items list
        elif item in ["socks", "innerwear", "belt", "tie"]:
            small_items.append(item)

        # If the item is important for quick access, store it in important_items list
        elif item in ["toiletries", "charger", "passport", "wallet"]:
            important_items.append(item)

        # Otherwise, store it in medium_items list
        else:
            medium_items.append(item)

    # Step 3: Create suitcase layers (bottom, middle, top) as empty lists
    bottom_layer = []   # used for heavy items
    middle_layer = []   # used for medium items
    top_layer = []      # used for delicate + important items
    side_gaps = []      # used for small items to fill spaces

    # Step 4: Place heavy items in the bottom layer
    for item in heavy_items:
        bottom_layer.append(item)

    # Step 5: Place medium items in the middle layer
    for item in medium_items:
        middle_layer.append(item)

    # Step 6: Place delicate items on the top layer to avoid damage
    for item in delicate_items:
        top_layer.append(item)

    # Step 7: Place important items on the top layer for easy access
    for item in important_items:
        top_layer.append(item)

    # Step 8: Place small items in the side gaps to use space efficiently
    for item in small_items:
        side_gaps.append(item)

    # Step 9: Print the final suitcase arrangement plan
    print("✅ SUITCASE PACKING PLAN:\n")
    print("Bottom Layer (Heavy items) ->", bottom_layer)
    print("Middle Layer (Medium items) ->", middle_layer)
    print("Top Layer (Delicate + Important items) ->", top_layer)
    print("Side Gaps (Small items) ->", side_gaps)

    # Step 10: Return the packing plan (optional)
    return bottom_layer, middle_layer, top_layer, side_gaps