from guizero import App, Text, Picture

cua_so = App("Thiệp Chúc mừng", bg = "lightblue", height=370)
chu = Text(cua_so, "Chúc mừng Sinh Nhật!")
chu.size = 22
chu.text_color= "darkblue"
chu1 = Text(cua_so, "Gửi từ: Lương Gia Huy")
chu1.text_size = 18
chu1.text_color = "yellow"
chu1.align= "bottom"
chu2 = Text(cua_so, "Chúc bạn một ngày sinh nhật tuyệt vời!")
chu2.size = 18
chu2.text_color = "red"
chu2.align = "bottom"
anh = Picture(cua_so, image="hopqua.png")

cua_so.display()