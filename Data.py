import streamlit as st
import pandas as pd

st.set_page_config(page_title="Predict PC Specs + Estimated Price By Pawarit Sahasomchok", layout="wide")
st.title("Predict PC Specs + Estimated Price By Pawarit Sahasomchok")

# --- โหลดข้อมูล Excel ---
@st.cache_data
def load_data():
    df = pd.read_excel("DATAPC.xlsx")
    df.columns = df.columns.str.strip()
    for col in df.select_dtypes(include='object').columns:
        df[col] = df[col].str.strip()
    return df

df = load_data()
st.success("โหลดข้อมูลเรียบร้อย!")

# --- ฟังก์ชัน clean + unique + sort ---
def clean_options(df, col_name):
    if col_name in df.columns:
        options = df[col_name].dropna().str.strip().unique()
        return sorted(options)
    return ["N/A"]

# --- Dropdown ตัวเลือก ---
age_options = clean_options(df, 'age')
usage_options = clean_options(df, 'why')
program_options = clean_options(df, 'Program')
program_count_options = clean_options(df, 'Program3')
screen_options = clean_options(df, 'Program4')
device_type_options = clean_options(df, 'Program7')
lifetime_options = clean_options(df, 'Program8')
upgrade_options = clean_options(df, 'Program9')
storage_options = clean_options(df, 'Program10')
cooling_options = clean_options(df, 'Program12')
accessories_options = clean_options(df, 'Program13')

# --- Spec Mapping + Pros/Cons ---
specs_table = {
    "Notebook พกพาสะดวก": {
        "CPU": "i3/i5", "RAM": "8GB", "GPU": "Integrated", "Storage": "256GB-512GB SSD",
        "Price": "20,000 – 35,000 บาท",
        "Pros": "เบา พกพาง่าย เหมาะงานเอกสาร/ออนไลน์",
        "Cons": "ประสิทธิภาพจำกัด ไม่เหมาะงานหนักหรือเกม AAA"
    },
    "Notebook Gaming เบา ๆ": {
        "CPU": "i5/i7", "RAM": "16GB", "GPU": "GTX 1650 / RTX 3050", "Storage": "512GB-1TB SSD",
        "Price": "35,000 – 50,000 บาท",
        "Pros": "พกพาได้ เล่นเกมเบา/กลางได้ ใช้พื้นที่น้อย",
        "Cons": "อัปเกรดได้จำกัด ประสิทธิภาพสู้ Desktop ไม่เต็มที่"
    },
    "Desktop PC": {
        "CPU": "i7/i9", "RAM": "32GB+", "GPU": "RTX 4070 / 4080", "Storage": "1TB-2TB SSD + HDD",
        "Price": "50,000+ บาท",
        "Pros": "ประสิทธิภาพสูง ทำงานหนัก/เกม AAA ลื่น อัปเกรดง่าย",
        "Cons": "ไม่สะดวกพกพา กินพื้นที่บนโต๊ะ"
    }
}

# --- Form กรอกข้อมูล ---
with st.form("user_input_form"):
    st.subheader("กรอกข้อมูลผู้ใช้")
    age = st.selectbox("ช่วงอายุ", age_options)
    usage = st.selectbox("ลักษณะการใช้งาน", usage_options)
    program = st.selectbox("โปรแกรมที่ใช้หลัก", program_options)
    program_count = st.selectbox("จำนวนโปรแกรมที่ใช้พร้อมกัน", program_count_options)
    screen_res = st.selectbox("ความละเอียดหน้าจอ", screen_options)
    device_type = st.selectbox("ชนิดเครื่องที่ต้องการ", device_type_options)
    lifetime = st.selectbox("อายุการใช้งานที่คาดหวัง", lifetime_options)
    upgrade = st.selectbox("ต้องการอัปเกรด?", upgrade_options)
    storage = st.selectbox("ความจุที่ต้องการ", storage_options)
    cooling = st.selectbox("ความต้องการเครื่องเงียบ/แรง", cooling_options)
    accessories = st.selectbox("จอ/คีย์บอร์ด/เมาส์", accessories_options)

    submitted = st.form_submit_button("แนะนำ Device + Spec")

    if submitted:
        # --- วิเคราะห์ Device ---
        heavy_usage_keywords = ["ตัดต่อวิดีโอ", "3D/เขียนแบบ", "งานเฉพาะด้าน", "เล่นเกมกราฟิกสูง", "เกม AAA", "AI"]
        recommended_devices = []

        # เช็คเงื่อนไขแล้วเลือกหลายตัวเลือกใกล้เคียง
        if any(k in usage for k in heavy_usage_keywords) or "เยอะ" in str(program_count) or "4K" in str(screen_res):
            recommended_devices.append("Desktop PC")
        if "เล่นเกมเบา" in usage or "น้อย" in str(program_count):
            recommended_devices.append("Notebook Gaming เบา ๆ")
        recommended_devices.append("Notebook พกพาสะดวก")  # ใส่เป็นตัวเลือกพื้นฐาน

        # --- สร้าง DataFrame แสดง Spec + Pros/Cons ---
        table_rows = []
        for device in recommended_devices:
            spec = specs_table.get(device, {})
            table_rows.append({
                "Device": device,
                "CPU": spec.get("CPU","N/A"),
                "RAM": spec.get("RAM","N/A"),
                "GPU": spec.get("GPU","N/A"),
                "Storage": spec.get("Storage","N/A"),
                "Estimated Price": spec.get("Price","N/A"),
                "Pros": spec.get("Pros","N/A"),
                "Cons": spec.get("Cons","N/A")
            })

        spec_table = pd.DataFrame(table_rows)
        st.subheader("Device + Spec ที่แนะนำ (เปรียบเทียบได้)")
        st.write(f"จำนวนโปรแกรม: {program_count}, ความละเอียดจอ: {screen_res}, ชนิดเครื่อง: {device_type}, ต้องการอัปเกรด: {upgrade}, อายุการใช้งาน: {lifetime}, ความจุ: {storage}, เครื่องเงียบ/แรง: {cooling}, อุปกรณ์: {accessories}")
        st.table(spec_table)

# เพิ่มลิงก์ไปยังโปรเจกต์อื่น
    st.markdown("""
    <div style="text-align:center; margin-top:20px;">
        <a href="https://profile-pawarit.streamlit.app/" target="_blank">
            <button style="
                background-color:#1B263B;
                color:white;
                border:none;
                border-radius:10px;
                padding:12px 28px;
                font-size:18px;
                cursor:pointer;
                transition:0.3s;
            ">💻 ไปยัง Profile</button>
        </a>
    </div>
    <div style="text-align:center; margin-top:20px;">
        <a href="https://docs.google.com/spreadsheets/d/10uTUdsi9WPKdrW1o0P0MlQiiFpXzDRxbtVPaVENqLEI/edit?usp=sharing" target="_blank">
            <button style="
                background-color:#1B263B;
                color:white;
                border:none;
                border-radius:10px;
                padding:12px 28px;
                font-size:18px;
                cursor:pointer;
                transition:0.3s;
            ">💻 ไปยัง DATA</button>
    <style>
    button:hover {
        background-color:#3E5C76 !important;
        transform: scale(1.05);
    }
    </style>
    """, unsafe_allow_html=True)

