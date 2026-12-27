import streamlit as st 
with st.form(key="idontknow", clear_on_submit=True):
    mon_khai_vi = ["Bánh mì trứng", "Cháo gà", "Súp ngô", "Bánh cuốn", "Salad rau củ", "Súp bí đỏ", "Trứng cuộn rau củ"]
    mon_chinh = ["Cơm rang dưa bò", "Phở bò", "Bún chả", "Cơm gà", "Mì xào hải sản", "Bún bò Huế", "Cơm sườn", "Mì Quảng", "Cá kho tộ", "Thịt kho trứng"]
    mon_trang_mieng = ["Chè đậu xanh", "Chè khúc bạch", "Rau câu dừa", "Bánh flan", "Sữa chua trái cây", "Kem vani", "Hoa quả dầm", "Chè bưởi", "Bánh ngọt", "Trái cây tươi"]
    c1 = st.multiselect("Bạn thích món khai vị nào nhất?", mon_khai_vi)
    c2 = st.multiselect("Món chính bạn yêu thích là gì?", mon_chinh)
    c3 = st.multiselect("Bạn thích ăn tráng miệng món gì?", mon_trang_mieng)
    submitted = st.form_submit_button("Xác nhận")
    if submitted:
        if len(c1) == 0 or len(c2) == 0 or len(c3) == 0:
            st.error("Error 111: Bạn chưa chọn một trong các món. Vui lòng thử lại!")
        else:
            st.write("**Món khai vị:**")
            for i in range(len(c1)):
                st.write("+)", c1[i])
            st.write("**Món chính**")
            for x in range(len(c2)):
                st.write("+)", c2[x])
            st.write("**Món tráng miệng**")
            for y in range(len(c3)):
                st.write("+)", c3[y])
