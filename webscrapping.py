import requests

page = requests.get("https://www.sme.sk")

#napis program ktory ulozi webstranku do textoveho suboru bez html taggov

status = True
text = ""

for i in page.text:
    if i == "<":
        status = False

    if status:
        text += i

    if i == ">":
        status = True
#print(page.text)
print(text)
