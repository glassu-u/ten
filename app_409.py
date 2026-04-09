import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import platform


# 1. 한글 폰트 설정 (이 부분은 수정하지 마세요)
def set_font():
    os_name = platform.system()
    if os_name == "Windows":
        plt.rc('font', family='Malgun Gothic')
    elif os_name == "Darwin":  # Mac
        plt.rc('font', family='AppleGothic')
    else:
        plt.rc('font', family='NanumBarunGothic')
    plt.rcParams['axes.unicode_minus'] = False


set_font()

# 앱 제목
st.title("📊 4.2.2 산점도 활용하기")

# 2. 파일 업로드 기능
uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=["csv"])

if uploaded_file is not None:
    # 데이터 로드 (표 출력 안 함)
    df = pd.read_csv(uploaded_file)

    # 3. 레이아웃 (왼쪽 설정 / 오른쪽 그래프)
    col1, col2 = st.columns([1, 2])

    with col1:
        st.subheader("📍 옵션 설정")
        all_cols = df.columns.tolist()

        x_col = st.selectbox("X축 컬럼 (예: 공부시간)", all_cols)
        y_col = st.selectbox("Y축 컬럼 (예: 점수)", all_cols)
        # [중요] 여기서 '전공'이나 '과목' 컬럼을 선택하세요!
        hue_col = st.selectbox("색으로 구분할 과목(전공) 컬럼", all_cols)

        show_line = st.checkbox("추세선 표시", value=True)

    with col2:
        # 데이터 전처리 (숫자 변환 및 에러 방지)
        plot_df = df.copy()
        plot_df[x_col] = pd.to_numeric(plot_df[x_col], errors='coerce')
        plot_df[y_col] = pd.to_numeric(plot_df[y_col], errors='coerce')
        plot_df = plot_df.dropna(subset=[x_col, y_col])

        if not plot_df.empty:
            fig, ax = plt.subplots(figsize=(8, 6))

            # [핵심] 수치형 색상 제거 버전
            # palette='bright'를 사용해 과목별로 뚜렷한 원색을 부여합니다.
            sns.scatterplot(
                data=plot_df,
                x=x_col,
                y=y_col,
                hue=hue_col,  # 오직 과목 이름으로만 색 구분
                palette='bright',  # 수치형 그라데이션 방지
                s=120,  # 점 크기
                ax=ax
            )

            # 빨간색 전체 추세선 추가
            if show_line:
                sns.regplot(
                    data=plot_df,
                    x=x_col,
                    y=y_col,
                    scatter=False,
                    color='red',
                    ax=ax
                )

            # 제목 및 그리드 설정
            ax.set_title(f"[{x_col}]와 [{y_col}] 상관관계 분석", fontsize=14, pad=15)
            ax.grid(True, linestyle='--', alpha=0.5)

            # 범례를 오른쪽 밖으로 빼서 보기 편하게 설정
            ax.legend(title=hue_col, bbox_to_anchor=(1.05, 1), loc='upper left')

            plt.tight_layout()
            st.pyplot(fig)

            st.success(f"현재 우측 범례를 통해 각 색상이 어떤 {hue_col}인지 확인 가능합니다.")
        else:
            st.warning("분석할 수 있는 수치 데이터가 없습니다.")
else:
    st.info("CSV 파일을 업로드하면 그래프가 나타납니다.")