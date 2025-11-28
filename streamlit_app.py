import streamlit as st

# Title
st.title("🧮 초등 수학: 곱셈구구 학습 앱")

st.write("이 앱은 막대모형으로 곱셈을 이해하고, 한 자리 수 곱셈 문제를 풀어볼 수 있도록 만들어졌습니다.")

# Section 0: 예시로 보는 곱셈 막대모형
st.write("곱셈은 **같은 수를 여러 번 더하는 것**이라는 원리에서 시작해요. 막대모형은 이 원리를 눈으로 볼 수 있게 도와줘요!")

# 곱셈의 원리 설명
st.header("🔍 곱셈의 원리 이해하기")
st.write("""
- 곱셈은 **반복되는 덧셈**이에요. 예를 들어 3 x 4는 4를 세 번 더하는 것, 즉 **4 + 4 + 4**와 같아요.
- 막대모형에서는 한 줄이 하나의 더해지는 수(피승수), 줄의 개수가 곱해지는 수(승수)를 의미해요.
- 그래서 곱셈은 '가로 × 세로 = 전체 칸 수'로 볼 수 있어요!
""")

st.write("아래 예시를 보면서 곱셈이 반복 덧셈이라는 사실을 직접 확인해봐요!")

# Section 0: 예시로 보는 곱셈 막대모형 (계속)
st.header("0. 예시로 보는 곱셈 막대모형")

examples = [(2,3),(3,4),(9,9)]
for x,y in examples:
    st.subheader(f"예시: {x} x {y}")
    for i in range(x):
        st.write("🟩 " * y)
    st.write(f"결과: **{x*y}**")

# Section 1: 막대모형 시각화
st.header("1. 막대모형으로 곱셈 이해하기")

a = st.number_input("첫 번째 수를 선택하세요 (1~9)", min_value=1, max_value=9, value=3)
b = st.number_input("두 번째 수를 선택하세요 (1~9)", min_value=1, max_value=9, value=4)

st.subheader(f"막대모형: {a} x {b}")

# Display blocks visually (grouped)
st.write("### 묶어서 보기")
grouped = [["🟦" for _ in range(b)] for __ in range(a)]

for row in grouped:
    st.write(" ".join(row))

st.write(f"➡️ {a}줄이 {b}개씩, 즉 {a} × {b} 입니다.")
for i in range(a):
    st.write("🟦 " * b)

st.write(f"결과: **{a*b}**")


# Section 2: 연습 문제
st.header("2. 한 자리 수 곱셈 연습 문제 풀기")

import random

if "num1" not in st.session_state:
    st.session_state.num1 = random.randint(1, 9)
if "num2" not in st.session_state:
    st.session_state.num2 = random.randint(1, 9)

num1 = st.session_state.num1
num2 = st.session_state.num2

st.subheader(f"문제: {num1} x {num2} = ?")
user_answer = st.number_input("정답을 입력하세요", min_value=0, max_value=81, step=1)

if st.button("정답 확인"):
    if user_answer == num1 * num2:
        st.success("정답이에요! 잘했어요! 🎉")
    else:
        st.error(f"아쉬워요! 정답은 {num1 * num2} 입니다.")

if st.button("새 문제 가져오기"):
    st.session_state.num1 = random.randint(1, 9)
    st.session_state.num2 = random.randint(1, 9)
    st.rerun()


# Section 3: 복습
st.header("3. 마무리 복습")
st.write("- 막대모형을 보며 곱셈이 '같은 수를 여러 번 더하는 것'이라는 점을 다시 한 번 떠올려보세요!\n- 연습 문제를 틀려도 괜찮아요. 계속 도전해보세요! 💪😄")
