import streamlit as st
st.title("Xây dựng thực đơn cho các bữa ăn!!!")
with st.form(key="idk2", clear_on_submit=True):
    lst_buasang = ["Bánh mì", "phở bò", "phở gà", "bún riêu", "bún chả", "xôi", "cháo lòng", "cháo gà", "bánh cuốn", "bánh bao", "mì Quảng", "hủ tiếu", "cơm tấm", "trứng ốp la", "bánh pancake", "ngũ cốc", "bánh mì kẹp trứng", "sữa chua trái cây", "sandwich", "trứng luộc"]
    lst_buatrua = ["Cơm gà", "cơm sườn", "cơm tấm", "cơm rang", "bún chả", "bún bò Huế", "bún thịt nướng", "bún đậu mắm tôm", "phở bò", "phở gà", "mì Quảng", "hủ tiếu", "bánh canh", "cá kho tộ", "thịt kho trứng", "gà kho gừng", "canh chua cá", "canh rau ngót thịt băm", "canh bí đỏ hầm xương", "canh cải nấu thịt băm", "canh mồng tơi nấu tôm", "canh cua rau đay", "canh khổ qua nhồi thịt", "canh bí xanh nấu tôm", "canh khoai tây cà rốt hầm xương", "canh nấm đậu phụ"]
    buatrua_canh = ["canh chua cá", "canh rau ngót thịt băm", "canh bí đỏ hầm xương", "canh cải nấu thịt băm", "canh mồng tơi nấu tôm", "canh cua rau đay", "canh khổ qua nhồi thịt", "canh bí xanh nấu tôm", "canh khoai tây cà rốt hầm xương", "canh nấm đậu phụ"]
    buatrua_man = ["Cơm gà", "cơm sườn", "cơm tấm", "cơm rang", "bún chả", "bún bò Huế", "bún thịt nướng", "bún đậu mắm tôm", "phở bò", "phở gà", "mì Quảng", "hủ tiếu", "bánh canh", "cá kho tộ", "thịt kho trứng", "gà kho gừng"]
    lst_buatoi = ["Cơm thịt kho trứng", "cơm cá kho", "cơm gà chiên", "cơm sườn nướng", "cơm rang dưa bò", "bún bò Huế", "bún thịt nướng", "phở bò", "canh chua cá", "canh rau ngót thịt băm", "canh bí đỏ hầm xương", "canh cải nấu thịt băm", "canh mồng tơi nấu tôm", "canh cua rau đay", "canh khổ qua nhồi thịt", "canh bí xanh nấu tôm", "canh khoai tây cà rốt hầm xương", "canh nấm đậu phụ"]
    buatoi_canh = ["canh chua cá", "canh rau ngót thịt băm", "canh bí đỏ hầm xương", "canh cải nấu thịt băm", "canh mồng tơi nấu tôm", "canh cua rau đay", "canh khổ qua nhồi thịt", "canh bí xanh nấu tôm", "canh khoai tây cà rốt hầm xương", "canh nấm đậu phụ"]
    buatoi_man = ["Cơm thịt kho trứng", "cơm cá kho", "cơm gà chiên", "cơm sườn nướng", "cơm rang dưa bò", "bún bò Huế", "bún thịt nướng", "phở bò"]
    s1 = st.multiselect("Đặt món cho buổi sáng", lst_buasang)
    s2 = st.multiselect("Đặt món cho buổi trưa", lst_buatrua)
    s3 = st.multiselect("Đặt món cho buổi tối", lst_buatoi)
    submitted = st.form_submit_button("Xác nhận!")
    if submitted:
        if len(s1) == 0:
            st.error("Error 111: Không có bữa sáng?")
        canh = 0
        man = 0
        for x in range(len(s2)):
            if s2[x] in buatrua_canh:
                canh += 1
            if s2[x] in buatrua_man:
                man += 1
        if not man >= 2 and not canh == 1:
            st.error("Error 222: Thiếu món mặn hay món canh buổi tối ( mặn 2 món trở lên và 1 canh tối thiẻu)")
        canh2 = 0
        man2 = 0
        for y in range(len(s3)):
            if s3[y] in buatrua_canh:
                canh2 += 1
            if s3[y] in buatrua_man:
                man2 += 1
        if not man2 >= 2 and not canh2 == 1:
            st.error("Error 333: Thiếu món mặn hay món canh buổi tối ( mặn 2 món trở lên và 1 canh tối thiẻu)")
        st.write("**Bữa sáng**")
        for a in range(len(s1)):
            st.write("+)", s1[a])
        st.write("**Bữa trưa**")
        for b in range(len(s2)):
            st.write("+)", s2[b])
        st.write("**Bữa tối**")
        for c in range(len(s3)):
            st.write("+)", s3[c])
