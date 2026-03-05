import streamlit as st
import pandas as pd

st.title("🚀 초스피드 엑셀 통합기")
st.write("여러 개의 엑셀 파일을 여기에 끌어다 놓으세요!")

# 파일 업로드 버튼
uploaded_files = st.file_uploader("엑셀 파일 선택", accept_multiple_files=True, type=['xlsx'])

if uploaded_files:
    all_data = [pd.read_excel(f) for f in uploaded_files]
    combined_df = pd.concat(all_data, ignore_index=True)
    
    st.success(f"총 {len(uploaded_files)}개의 파일이 합쳐졌습니다!")
    st.dataframe(combined_df.head()) # 결과 미리보기
    
    # 다운로드 버튼
    st.download_button(
        label="합쳐진 파일 다운로드",
        data=combined_df.to_csv(index=False).encode('utf-8'),
        file_name="merged_data.csv"
    )