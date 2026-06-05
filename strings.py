name = input("enter your name:")
email = input("enter your email:")
comment = input("enter your comment:")
feedback = input("enter your feedback:")
comment = comment.lower().strip()
print("\nextracted data:")
print("name", name)
print("email", email)
print("comment", comment)
print("feedback", feedback)
keyword = input("enter a keyword to search in comment:")
if keyword in comment:
    print("keyword found in comment")   
else:
    print("keyword not found in comment")
    comment = comment.replace("bad","poor")
print("\n-- coustomer feedback --")
print("name", name)
print("email", email)
print("comment", comment)
print("feedback", feedback)
if "good" or "excellent" in comment:
    print("positive feedback")
elif "bad" or "poor" in comment:
    print("negative feedback")
else:
    print("neutral feedback") 
