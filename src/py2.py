 #71. Write a Python program to move all spaces to the front of a given string in a single traversal.
p=input("Hãy ghi vào đây:")
result=p.count(" ")
p=p.replace(" ","")
final=" "*result+p
print(final)