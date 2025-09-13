# 料理計算アプリ README

## 概要

このアプリは、材料の重量から必要な塩分量やクリームシチューの材料比率を計算できるWebアプリです。Streamlitを使用して作成されています。

## 使い方

### ローカル実行

1. Python仮想環境を作成・アクティベート

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

2. 必要なパッケージをインストール

   ```powershell
   pip install -r requirements.txt
   ```

3. アプリを起動

   ```powershell
   streamlit run app.py
   ```

4. ブラウザで `http://localhost:8501` にアクセスし、「塩分計算」または「クリームシチュー計算」タブを選択して利用してください。

### VS Code デバッグ実行

1. Python拡張機能をインストール
2. 仮想環境のPythonインタープリターを選択
3. F5キーで「Python デバッガー: Streamlit (venv)」を実行

## 機能

### 塩分計算タブ
- **容器選択**: ホットクック、各種ボウル、十得鍋など事前定義された容器から選択可能
- **重量入力**: 材料の総重量を入力（容器込み重量でも可）
- **自動計算**: 容器重量を差し引いた正味重量から0.8%の塩分量を算出
- **結果表示**: st.metricによる見やすい表示

### クリームシチュー計算タブ  
- **容器選択**: 塩分計算と同様の容器選択機能
- **重量入力**: 具材の総重量を入力
- **自動計算**: 正味重量から以下を算出
  - 小麦粉: 具材重量の3%
  - 水: 具材重量の20%  
  - 牛乳: 具材重量の20%
  - 塩: （具材+小麦粉+水+牛乳）の合計重量の0.6%
- **結果表示**: 2カラム×2行のst.metricによる整理された表示

### 共通機能
- **エラーハンドリング**: 未入力・負の値・容器重量超過時のエラー表示
- **レスポンシブデザイン**: wide レイアウトでモバイル対応
- **容器重量自動差し引き**: 選択した容器重量を自動で材料重量から差し引いて計算

## 対応容器

| 容器名 | 重量 |
|--------|------|
| ホットクック | 560g |
| ボウル（白） | 115g |
| ボウル（柳宗理） | 500g |
| ボウル（無印） | 230g |
| 十得鍋（16cm） | 574g |
| なし | 0g |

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
├── README.md           # 使用方法とデプロイ手順
└── .vscode/
    └── launch.json     # VS Code デバッグ設定
```

## 技術仕様

- **フレームワーク**: Streamlit
- **言語**: Python 3.8+
- **設計**: クラスベース設計（ContainerManager, SaltCalculator, CreamStewCalculator, CookingApp）
- **UI**: タブ切替、st.metric表示、エラーハンドリング
- **レイアウト**: wide設定によるレスポンシブ対応

## ライセンス

MIT
