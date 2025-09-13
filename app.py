# app.py
"""
Streamlit料理計算アプリ
仕様: streamlit_cooking_app_prompt.md参照
"""
from typing import Dict
import streamlit as st

# 容器管理クラス
class ContainerManager:
    """
    容器の種類と重量を管理するクラス
    """
    containers: Dict[str, int] = {
        "ホットクック": 560,
        "ボウル（白）": 115,
        "ボウル（柳宗理）": 500,
        "ボウル（無印）": 230,
        "十得鍋（16cm）": 574,
        "なし": 0
    }

    @classmethod
    def get_weight(cls, name: str) -> int:
        """
        容器名から重量を取得
        """
        return cls.containers.get(name, 0)

    @classmethod
    def get_names(cls) -> list:
        """
        容器名一覧を取得
        """
        return list(cls.containers.keys())

# 塩分計算クラス
class SaltCalculator:
    """
    材料重量から塩分量を計算するクラス
    """
    SALT_RATIO: float = 0.008  # 0.8%

    @staticmethod
    def calculate_salt(material_weight: float) -> float:
        """
        材料重量から塩分量を計算
        """
        if material_weight <= 0:
            raise ValueError("材料重量は正の数で入力してください。")
        return round(material_weight * SaltCalculator.SALT_RATIO, 1)

# クリームシチュー計算クラス
class CreamStewCalculator:
    """
    具材重量からクリームシチュー材料を計算するクラス
    """
    FLOUR_RATIO: float = 0.03   # 小麦粉 3%
    WATER_RATIO: float = 0.20   # 水 20%
    MILK_RATIO: float = 0.20    # 牛乳 20%
    SALT_RATIO: float = 0.006   # 塩 0.6%

    @staticmethod
    def calculate(material_weight: float) -> Dict[str, float]:
        """
        具材重量から各材料の重量を計算
        """
        if material_weight <= 0:
            raise ValueError("具材重量は正の数で入力してください。")
        flour = round(material_weight * CreamStewCalculator.FLOUR_RATIO, 1)
        water = round(material_weight * CreamStewCalculator.WATER_RATIO, 1)
        milk = round(material_weight * CreamStewCalculator.MILK_RATIO, 1)
        total = material_weight + flour + water + milk
        salt = round(total * CreamStewCalculator.SALT_RATIO, 1)
        return {"flour": flour, "water": water, "milk": milk, "salt": salt}

# Streamlitアプリメインクラス
class CookingApp:
    """
    Streamlit料理計算アプリのUI制御クラス
    """
    def __init__(self):
        st.set_page_config(page_title="料理計算アプリ", layout="wide")
        self.run()

    def run(self):
        st.title("料理計算アプリ")
        tab_salt, tab_stew = st.tabs(["塩分計算", "クリームシチュー計算"])
        with tab_salt:
            self.salt_tab()
        with tab_stew:
            self.stew_tab()

    def salt_tab(self):
        st.header("塩分計算")

        # 容器はデフォルトで「なし」を選択
        names = ContainerManager.get_names()
        none_index = names.index("なし") if "なし" in names else 0
        container = st.selectbox("容器を選択", names, index=none_index)

        material_weight = st.number_input(
            "材料の重量 (g)",
            min_value=0.0,
            value=0.0,
            step=1.0,
            format="%0.1f",
            placeholder="例: 500"
        )

        container_weight = ContainerManager.get_weight(container)

        # ボタン押下後にのみバリデーション＋計算を実行
        if st.button("計算する", key="salt_calc"):
            try:
                if material_weight <= 0:
                    st.warning("材料重量を入力してください。")
                    return

                calc_weight = material_weight - container_weight
                if calc_weight <= 0:
                    st.error("材料重量が容器重量より小さいです。正しい値を入力してください。")
                    return

                salt = SaltCalculator.calculate_salt(calc_weight)
                st.success("計算結果")
                st.metric("必要な塩分量", f"{salt} g")
                st.caption(f"計算に使用した正味重量: {calc_weight:.1f} g（材料 {material_weight:.1f} g - 容器 {container_weight} g）")
            except Exception as e:
                st.error(str(e))

        st.caption("※容器重量は自動で差し引かれます")

    def stew_tab(self):
        st.header("クリームシチュー計算")

        # 容器はデフォルトで「なし」を選択
        names = ContainerManager.get_names()
        none_index = names.index("なし") if "なし" in names else 0
        container = st.selectbox("容器を選択", names, index=none_index, key="stew_container")

        material_weight = st.number_input(
            "具材の重量 (g)",
            min_value=0.0,
            value=0.0,
            step=1.0,
            format="%0.1f",
            placeholder="例: 400"
        )

        container_weight = ContainerManager.get_weight(container)

        if st.button("計算する", key="stew_calc"):
            try:
                if material_weight <= 0:
                    st.warning("具材重量を入力してください。")
                    return

                calc_weight = material_weight - container_weight
                if calc_weight <= 0:
                    st.error("具材重量が容器重量より小さいです。正しい値を入力してください。")
                    return

                result = CreamStewCalculator.calculate(calc_weight)

                st.success("計算結果")
                c1, c2 = st.columns(2)
                with c1:
                    st.metric("小麦粉", f"{result['flour']} g")
                    st.metric("牛乳", f"{result['milk']} g")
                with c2:
                    st.metric("水", f"{result['water']} g")
                    st.metric("塩", f"{result['salt']} g")

                st.caption(f"計算に使用した正味重量: {calc_weight:.1f} g（具材 {material_weight:.1f} g - 容器 {container_weight} g）")
            except Exception as e:
                st.error(str(e))

        st.caption("※容器重量は自動で差し引かれます")

if __name__ == "__main__":
    CookingApp()
