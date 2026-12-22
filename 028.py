import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="PET HISTORY SYSEM",
    page_icon="🐾"
)

#กำหนดราคาค่ารักษา
prices = {
    "ตรวจสุขภาพ":200,
    "ฉีดวัคซีน":350,
    "ค่ายา":150,
    "ทำแผล":250,
    "ตรวจเลือด":500
}

#แสดงหัวข้อเว็บไซต์
st.title("🐾PET HISTORY SYSEM")
st.write("ระบบบันทึกประวัติสัตว์เลี้ยงและค่ารักษา")

st.divider()

#แสดงราคาค่ารักษา
st.subheader("ข้อมูลสัตว์")

cursor.execute("SELECT COUNT(*) FROM pets")
total = cursor.fetchone()[0]

col1, col2, col3, col4, col5= st.columns(5)
with col1:
  st.info("ตรวจสุขภาพ")
  st.write("200 บาท")

with col2:
  st.info("ฉีดวัคซีน")
  st.subheader("350 บาท")

with col3:
  st.info("ค่ายา")
  st.write("150 บาท")

with col4:
  st.info("ทำแผล")
  st.write("250 บาท")

  with col5:
  st.info("ตรวจเลือด")
  st.write("500 บาท")

st.divider()

#กรอกข้อมูลสัตว์เลี้ยง
st.subheader("ข้อมูลสัตว์เลี้ยง")
name = st.text_input("ชื่อสัตว์เลี้ยง")
animal = st.selectbox(
    "เลือกประเภทสัตว์",
    ["สุนัข","แมว","กระต่าย","นก","อื่นๆ"]
)
owner = st.text_input("ชื่อเจ้าของ")

st.divider()

st.subheader("เลือกรายการรักษา")

treatment = st.selectbox(
    "ประเภทการรักษา",
    ["ตรวจสุขภาพ","ฉีดวัคซีน","ค่ายา","ทำแผล","ตรวจเลือด"]
)
quantity = st.number_input(
    "จำนวนครั้ง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[treatment]
total = price * quantity

st.write("ราคาต่อครั้ง: ",price,"บาท")
st.write("จำนวนครั้ง: ",quantity,"ครั้ง")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการรักษา"):
  if name == " "or owner ==" ":
    st.error("กรุณากรอกข้อมูลสัตว์เลี้ยงให้ครบ")
  else:
    st.success("บันทึกข้อมูลเรียบร้อยแล้ว!")

    st.subheader("สรุปข้อมูลการรักษา")

    st.write("ชื่อสัตว์เลี้ยง:",name)
    st.write("ประเภทสัตว์:",animalt)
    st.write("ชื่อเจ้าของ:",owner)
    st.write("รายการรักษา:",treatment)
    st.write("จำนวนครั้ง:",quantity,"ครั้ง")
    st.write("ราคาต่อครั้ง:",price,"บาท")

    st.success(f"ยอดค่ารักษาทั้งหมด: {total:,}บาท")
st.caption("🐾PET HISTORY SYSEM")
