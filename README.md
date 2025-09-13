# 料理計算アプリ README

## 概要

このアプリは、材料の重量から必要な塩分量やクリームシチューの材料比率を計算できるWebアプリです。Streamlitを使用して作成されています。

## 使い方

1. 必要なパッケージをインストールします。

   ```powershell
   pip install -r requirements.txt
   ```

2. アプリを起動します。

   ```powershell
   streamlit run app.py
   ```

3. ブラウザで表示されるUIから「塩分計算」または「クリームシチュー計算」タブを選択し、必要な値を入力してください。

## 機能

- 塩分計算: 材料重量と容器を選択すると、必要な塩分量を自動計算します。
- クリームシチュー計算: 具材重量を入力すると、各材料の必要量を自動計算します。
- エラーハンドリング: 負の値や不正な値はエラー表示されます。
- モバイル対応: レスポンシブデザインでスマートフォンでも快適に利用可能です。

## デプロイ方法（Streamlit Cloud）

1. GitHubリポジトリに本アプリのファイル（app.py, requirements.txt, README.md）をアップロードします。

2. [Streamlit Cloud](https://streamlit.io/cloud) にアクセスし、GitHubリポジトリを連携します。

3. デプロイ対象ファイルとして `app.py` を指定します。

4. requirements.txtが自動でインストールされ、Web上でアプリが公開されます。

## ファイル構成

```text
cooking-calculator/
├── app.py              # メインアプリケーション
├── requirements.txt    # 依存関係
└── README.md           # 使用方法とデプロイ手順
```

## ライセンス

MIT
