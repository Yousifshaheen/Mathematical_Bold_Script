import streamlit as st

# دالة التحويل الخاصة بك
def to_bold_script(text):
    upper_start = 0x1D4D0
    lower_start = 0x1D4EA
    result = []
    for ch in text:
        if 'A' <= ch <= 'Z':
            result.append(chr(upper_start + (ord(ch) - ord('A'))))
        elif 'a' <= ch <= 'z':
            result.append(chr(lower_start + (ord(ch) - ord('a'))))
        else:
            result.append(ch)
    return ''.join(result)

# واجهة التطبيق
st.set_page_config(page_title="محول الخطوط", page_icon="✨")
st.title("✨ محول الخطوط الأنيق")
st.write("أدخل اسمك بالإنجليزية ليتحول إلى الخط المزخرف")

user_input = st.text_input("اكتب اسمك هنا:")

if user_input:
    converted_text = to_bold_script(user_input)
    st.subheader("النتيجة:")
    st.code(converted_text, language=None)
    st.success("تم التحويل بنجاح! يمكنك نسخ النص أعلاه.")