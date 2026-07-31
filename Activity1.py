string=input("Enter word")
charac=input("Enter character")
i=0
count=0
while i < len(string):
    if string[i]==charac:
        count=count+1
    i=i+1
print(count)
