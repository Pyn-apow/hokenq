import streamlit as st

st.set_page_config(page_title="マルバツクイズ（93問・正誤判定付き）")

st.title("マルバツクイズ（全93問）")

# -------------------------
# 正解データ（True=○, False=×）
# -------------------------
TF = [True,False,False,True,True,True,True,True,True,True,
      True,False,False,False,False,False,True,False,True,True,
      False,False,False,True,True,True,False,True,False,True,
      False,True,True,True,False,True,True,True,False,False,
      True,True,False,True,False,False,True,True,False,False,
      True,True,True,True,False,False,False,True,True,False,
      True,False,False,False,True,True,False,True,False,False,
      False,False,True,False,True,False,False,False,False,True,
      True,False,True,False,True,True,True,True,False,False,
      False,True,True]

# True/False → ○/× に変換
correct_answers = {
    i + 1: "○" if TF[i] else "×"
    for i in range(len(TF))
}

# セッション状態初期化
if "answers" not in st.session_state:
    st.session_state.answers = {}

# 問題表示
for i in range(1, 94):
    st.subheader(f"第{i}問")

    answer = st.radio(
        label=f"Q{i}",
        options=["○", "×"],
        key=f"q_{i}",
        horizontal=True
    )

    st.session_state.answers[i] = answer

st.divider()

# 採点
if st.button("採点する"):
    score = 0
    st.subheader("採点結果")

    for i in range(1, 94):
        user_answer = st.session_state.answers.get(i)
        correct = correct_answers[i]

        if user_answer == correct:
            st.write(f"第{i}問：⭕ 正解")
            score += 1
        else:
            st.write(f"第{i}問：❌ 不正解（正解：{correct}）")

    st.success(f"あなたの得点：{score} / 93")
