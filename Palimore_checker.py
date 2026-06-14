My_list = ["mummy", "hannah", "mom", "murder for a jar of red rum", "clown", "seagull", "tomatto", "no lemon", "no melon", "some men interpret nine memos", "madam"]
for items in My_list:
    clean_items = items.lower().replace("", "").replace("", "")
    
    if clean_items == clean_items[::-1]:
        print(f"{items}is a palindrome")
    else:
        print(f"{items} is not a palindrome")

