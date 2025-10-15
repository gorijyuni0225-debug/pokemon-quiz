
import streamlit as st
import random

st.set_page_config(page_title='ポケモンクイズ', page_icon='🔥', layout='centered')

# タイトルと説明
st.markdown("<h1 style='color:#e53935;text-align:center;'>❤️ ポケモンセンター風クイズ ❤️</h1>", unsafe_allow_html=True)
st.write("10問の中からランダムに出題！挑戦してみよう🔥")

# 問題データ
questions = [
    ("ピカチュウのタイプは？", ["でんき","ほのお","みず","くさ"], 0, "ピカチュウは でんきタイプ！"),
    ("初代の主人公の名前（デフォルト）は？", ["ケン","サトシ","レッド","ヒロシ"], 2, "公式設定では『レッド』。"),
    ("フェアリータイプが登場したのは？", ["第4世代","第5世代","第6世代","第7世代"], 2, "XY（第6世代）で登場！"),
    ("ミュウツーの図鑑番号は？", ["150","151","249","250"], 0, "ミュウツーはNo.150。"),
    ("エーフィ進化条件は？", ["昼＋なつき度", "夜＋なつき度", "月の石", "太陽の石"], 0, "昼＋なつきでエーフィ！"),
    ("アルセウスの分類名は？", ["かみポケモン","そうぞうポケモン","しんわポケモン","きせきポケモン"], 1, "アルセウスは『そうぞうポケモン』。"),
    ("ルカリオのタイプは？", ["かくとう・はがね","はがね・あく","フェアリー・かくとう","あく・はがね"], 0, "ルカリオは かくとう・はがねタイプ！"),
    ("ポケモンNo.000に登録される特別な存在は？", ["ミッシングノ","ミュウ","メタモン","アンノーン"], 0, "バグポケモン『ミッシングノ』。"),
    ("ポケモンの生みの親といえば？", ["田尻智","宮本茂","増田順一","杉森建"], 0, "田尻智さんがポケモンの原案者。"),
    ("SVの舞台『パルデア地方』のモデル国は？", ["アメリカ","フランス","スペイン","日本"], 2, "パルデアはスペインがモデル。"),
]

random.shuffle(questions)

score = 0

# 出題ループ
for i, (q, choices, ans, exp) in enumerate(questions, start=1):
    st.markdown(f"<h3 style='color:#d32f2f;'>Q{i}. {q}</h3>", unsafe_allow_html=True)
    picked = st.radio("選択肢を選ぼう", choices, index=None, key=i)
    if picked:
        if choices.index(picked) == ans:
            st.success("✅ 正解！")
            score += 1
        else:
            st.error(f"❌ 不正解… 正解は『{choices[ans]}』")
        st.info(f"💡 解説: {exp}")
        st.divider()

# 結果表示
st.markdown(f"<h2 style='text-align:center;'>🎉 結果: {score}/{len(questions)} 問正解！</h2>", unsafe_allow_html=True)
if score == len(questions):
    st.success("👑 完全無欠のポケモンマスター！")
elif score >= 7:
    st.info("🔥 エリートトレーナー！")
elif score >= 4:
    st.warning("💪 まずまずの実力！")
else:
    st.error("😅 修行の旅はまだ始まったばかり…")
