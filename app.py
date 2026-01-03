import streamlit as st

# Tajuk App
st.title("🤖 Siapa Saya Dalam Dunia ASK")
st.subheader("Game Orientasi + Chat Peserta dengan Nama")

# Bilangan peserta default
n = 15

# Senarai peserta
peserta_list = [f"Peserta {i+1}" for i in range(n)]

# Simpan status peserta
if "status" not in st.session_state or len(st.session_state.status) != n:
    st.session_state.status = ["❌"] * n

# Simpan chat
if "chat" not in st.session_state:
    st.session_state.chat = []

st.write("""
Setiap peserta teka kad masing-masing.  
Bila dah yakin, tekan Complete.  
Gunakan ruang chat untuk bertanya YA/TIDAK kepada rakan.
""")

# Pilih siapa hantar mesej
penghantar = st.selectbox("Pilih peserta yang hantar mesej:", peserta_list)

# Taip mesej
chat_input = st.text_input("Taip mesej dan tekan Enter:", key="chat_input")
if chat_input:
    st.session_state.chat.append(f"{penghantar}: {chat_input}")
    st.experimental_rerun()  # refresh untuk paparkan mesej baru

# Papar chat
st.markdown("### 💬 Chat Peserta")
for msg in st.session_state.chat:
    st.write(msg)

st.markdown("---")

# Papar status semua peserta & butang Complete
st.markdown("### 📋 Status Peserta")
for i in range(n):
    col1, col2 = st.columns([3, 1])
    with col1:
        st.write(f"{peserta_list[i]}: {st.session_state.status[i]}")
    with col2:
        if st.session_state.status[i] != "✅":
            if st.button(f"Complete {i+1}", key=f"btn{i}"):
                st.session_state.status[i] = "✅"
                st.success(f"{peserta_list[i]} telah Complete!")

st.markdown("---")

# Semak semua Complete
if all(s == "✅" for s in st.session_state.status):
    st.balloons()
    st.success("🎉 Semua peserta telah Complete! Sistem berjaya ✅")
else:

    st.info("Masih ada peserta yang belum Complete.")
