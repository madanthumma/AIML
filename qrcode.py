import pyqrcode
url="welcome to aiml workshop"
k=pyqrcode.create(url)
k.svg("lbrce.svg",scale=20)
