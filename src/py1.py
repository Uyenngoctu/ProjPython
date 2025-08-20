#1. Write a  Python program to calculate the length of a string.
x=input("Chuỗi là:")
a=len(x)
print(a)

#3. Write a  Python program to get a string made of the first 2 and last 2 characters of a given string. If the string length is less than 2, return the empty string instead.
a=input("Nhập:")
if len(a)<2:
    print("")
else:
    s= a[:2] + a[-2:]
    print(s)

#4. Write a  Python program to get a string from a given string where all occurrences of its first char have been changed to '$', except the first char itself.
x=input("chuỗi có tên:")
s=x[0]
new_string=s+x[1:].replace(s,"$")
print(new_string)

#5. Write a  Python program to get a single string from two given strings, separated by a space and swap the first two characters of each string.
str_1=str(input("Nhập vào:"))
str_2=str(input("Nhập vào:"))
print(str_2+" "+str_1)

#6. Write a Python program to add 'ing' at the end of a given string (length should be at least 3). If the given string already ends with 'ing', add 'ly' instead. If the string length of the given string is less than 3, leave it unchanged.
chuoi=str(input("Gán:"))
a=len(chuoi)
if a>=3 and chuoi.endswith("ing"):
    chuoi=chuoi+"ly"
else:
    chuoi=chuoi+"ing"
print(chuoi)

#7. Write a  Python program to find the first appearance of the substrings 'not' and 'poor' in a given string. If 'not' follows 'poor', replace the whole 'not'...'poor' substring with 'good'. Return the resulting string.
n=input("Có chuỗi:")
if "not" and "poor" in n and "not"<"poor":
    x=n.replace("not"and"poor","good")
else:
    x=n
print(x)

#8. Write a  Python function that takes a list of words and return the longest word and the length of the longest one.
my_list=input("Nhập 1 dãy các từ:").split(",")
longest_word=""
length=0
for word in my_list:
    if len(word)>length:
        longest_word=word
        length=len(word)
print(longest_word)
print(length)

#9. Write a Python program to remove the nth index character from a nonempty string.
e=input("Chuỗi ban đầu:")
q=int(input("Chỉ số muốn xóa:"))
if 0<=q<len(e):
    new=e[:q]+e[q+1:]
    print("Chuỗi sau khi xóa",new)

#10. Write a  Python program to change a given string to a newly string where the first and last chars have been exchanged.
string=input("Gõ vào:")
if len(string)>1:
    new_string=string[-1]+string[1:-1]+string[0]
print(new_string)

#11. Write a Python program to remove characters that have odd index values in a given string.
i=input("ghi vào đây:")
new=""
for x in range(len(i)):
    if x%2==0:
        new=new+i[x]
print(new)

#13. Write a  Python  script that takes input from the user and displays that input back in upper and lower cases.
script=input("Gõ:")
print(script.lower())
print(script.upper())

#14. Write a Python program that accepts a comma-separated sequence of words as input and prints the distinct words in sorted form (alphanumerically).
danh_sach=input("Nhập chuỗi các từ:")
danh_sach=danh_sach.split(",")
print("List ban đầu:",danh_sach)
danh_sach.sort()
print("List mới:",danh_sach)

#17. Write a Python function to get a string made of 4 copies of the last two characters of a specified string (length must be at least 2).
a=input("Hãy nhập:")
s=a[-2:]*4
print(s)

#18. Write a  Python function to get a string made of the first three characters of a specified string. If the length of the string is less than 3, return the original string.
k=input("Ghi vào đây:")
if len(k)>3:
    k=k[:3]
print(k)

#19. Write a Python program to get the last part of a string before a specified character.
q=input("Chuỗi ban đầu:")
s=input("Kí tự muốn loại bỏ")
if s in q:
    new=q.split(s)[0]
print("Chuỗi mới sau khi bỏ kí tự:", new)

#20. Write a  Python function to reverse a string if its length is a multiple of 4.
chuoi=input("Ghi vào chuỗi:")
if len(chuoi)%4==0:
    chuoi=chuoi[::-1]
print (chuoi)

#21. Write a Python function to convert a given string to all uppercase if it contains at least 2 uppercase characters in the first 4 characters.
h=input("Hãy nhập:")
for i in h:
    if i.upper() in h[:4]:
        h=h.upper()
print(h)

#22.Write a  Python program to sort a string lexicographically.
n=input("Hãy ghi vào đây:")
n=n.split(",")
print("Dãy cũ:",n)
new=sorted(n)
print("Dãy mới",new)

#23. Write a Python program to remove a newline in Python.
x1=input("Ghi:")
x2=input("Ghi:")
new_line=(x1+x2).replace("\n","")
print(new_line)

#24. Write a Python program to check whether a string starts with specified characters.
k=input("hãy nhập vào:")
l=input("hãy nhập vào:")
if k.startswith(l):
    print("True")
else:
    print("False")


#29. Write a Python program to set the indentation of the first line.
a=input("Nhập vào đây:")
ident=int(input("Nhập số:"))
new_text=" "*ident+a
print(new_text)

#30. Write a Python program to print the following numbers up to 2 decimal places.
number=float(input("hãy nhập:"))
print(f"Number:{number:.2f}")

#31. Write a Python program to print the following numbers up to 2 decimal places with a sign.
numberss=float(input("hãy nhập:"))
print(f"Number:{numberss:+.2f}")

#32. Write a Python program to print the following positive and negative numbers with no decimal places
z=float(input("Số này là:"))
print(f"number: {z:+0f}")

#35. Write a Python program to display a number with a comma separator.
I=int(input("go:"))
print(f"New_number:{I:,}")

#36. Write a Python program to format a number with a percentage.
z=float(input("Put:"))
print(f"New:{z:.2%}")

#38. Write a Python program to count occurrences of a substring in a string.
l=input("chuỗi chính:")
k=input("Chuỗi con cần tìm:")
count=l.count(k)
print(count)

#39. Write a  Python program to reverse a string.
r=input("Write:")
s=r[::-1]
print(s)


#40. Write a Python program to reverse words in a string.
j=input("ghi:")
j=j.split()
print (" ".join(j[::-1]))

#41. Write a  Python program to strip a set of characters from a string.
p=input("hãy ghi:")
f=input("các kí tự muốn loại bỏ:")
for k in f:
    p=p.replace(k,"")
print(p)

#42. Write a Python program to count repeated characters in a string.
t=input("Cho chuỗi sau đây:")
for i in set(t):
    count=t.count(i)
    if count>1:
        print(f"'{i}' xuất hiện lần thứ {count}")


#45. Write a  Python program to check whether a string contains all letters of the alphabet.
m=input("Hãy nhập vào đây dãy:")
letters={i for i in m if i.isalpha()}
if len(letters)==26:
    print("Chuỗi có đủ các kí tự trong bảng chữ cái")
else:
    print("Chuỗi ko có đủ các kí tự trong bảng chữ cái")

#46. Write a Python program to convert a given string into a list of words.
s=input("Câu nhập vào:")
s=s.split()
print(s)

#47. Write a  Python program to lowercase the first n characters in a string.
m=input("gõ vào đây:")
m=m[0].lower()+m[1:]
print(m)

#48. Write a Python program to swap commas and dots in a string
t=input("Ghi số:")
new_string=t.replace(",","#")
new_string=new_string.replace(".",",")
final_string=new_string.replace("#",".")
print(final_string)

#49. Write a Python program to count and display vowels in text.
vowels="auieoAOIEU"
a=input("Nhập vào đây:")
tong=0
find=""
for n in a:
    if n in vowels:
        find=find+n
        tong=tong+1
print(find)
print(tong)

#50. Write a Python program to split a string on the last occurrence of the delimiter.
u=input("Ta có chuỗi:")
xoa=input("Kí tự muốn xóa:")
n=u.rsplit(xoa,1)
print(n)

#51. Write a  Python program to find the first non-repeating character in a given string.
s=input("Hãy nhập vào đây 1 chuỗi:")
found=False
for char in s:
    if s.count(char)==1:
        print("Ký tự đầu tiên ko lặp lại là:",char)
        found=True
        break
if not found:
    print("Ko tìm thấy ký tự ko lặp lại")

#53. Write a Python program to find the first repeated character in a given string.
k=input("Hãy nhập vào đây chuỗi:")
first=False
for i in k:
    if k.count(i)>1:
        print("Kí tự đầu tiên lặp lại là:",i)
        found=True
        break

#55.Write a Python program to find the first repeated word in a given string.
l=input("Hãy nhập vào đây:")
l=l.split()
find=False
for i in l:
    if l.count(i)>1:
        print("Từ đầu tiên lặp lại là:",i)
        found=True
        break

#57.Write a  Python program to remove spaces from a given string.
x=input("Ghi vào đây:")
new=x.replace(" ","")
print (new)

#58. Write a Python program to move spaces to the front of a given string.
h=input("Hãy nhập từ bàn phím chuỗi:")
space=h.count(" ")
word=h.replace(" ","")
new=" "*space+word
print(new)

#60. Write a  Python program to capitalize the first and last letters of each word in a given string.
a=input("ghi vào đây:")
news=a[0].upper()+a[1:]+a[-1].upper()
print(news)

#61. Write a Python program to remove duplicate characters from a given string.
a=input("Hãy nhập vào đây chuỗi từ bàn phím:")
b=set()
final=""
for i in a:
    if i not in b:
        final=final+i
        b.add(i)
print(final)

#62. Write a Python program to compute the sum of the digits in a given string.
q=input("ghi vào đây:")
tong=0
for i in q:
    if i.isdigit():
        tong=tong+int(i)
print(tong)

 #71. Write a Python program to move all spaces to the front of a given string in a single traversal.
p=input("Hãy ghi vào đây:")
result=p.count(" ")
p=p.replace(" ","")
final=" "*result+p
print(final)

#72. Write a Python program to remove all characters except a specified character from a given string.
r=input("Hãy nhập vào đây:")
t=input("Chữ muốn giữ:")
final=""
for i in r:
    if i==t:
        final=final+i
print(final)

#79. Write a Python program to find the smallest and largest words in a given string.
o=input("Hãy ghi vào đây chuỗi:")
o=o.split()
smallest=min(o,key=len)
largest=max(o,key=len)
print(smallest)
print(largest)

#84. Write a Python program to swap cases in a given string.
y=input("hãy ghi vào đây 1 chuỗi:")
result=""
for i in y:
    if i.isupper():
        result=result+i.lower()
    elif i.lower():
        result=result+i.upper()
    else:
        result=result+i
print(result)

#86. Write a  Python program to delete all occurrences of a specified character in a given string.
p=input("Gõ vào đây chuỗi:")
f=input("Kí tự sẽ bị bỏ:")
for i in p:
    if i==f:
        p=p.replace(i,"")
print(p)

#91. Write a Python program to convert a given heterogeneous list of scalars into a string.
u=input("Hãy nhập:")
danh_sach=u.split(",")
string=""
for i in danh_sach:
    string=string+str(i)
print(string)





