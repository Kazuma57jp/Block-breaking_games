# Block-breaking_games

このゲームはPythonとpygameを使ったシンプルなブロック崩しです。

## 実行方法

1. 仮想環境を有効化
   ```bash
   source myenv/bin/activate
   ```
2. 必要なライブラリをインストール
   ```bash
   pip install pygame
   ```
3. ゲームを起動
   ```bash
   python block_breaking_game.py
   ```

## ゲーム説明
- スタートボタンをクリックするとゲーム開始
- パドル（バー）を左右キーで操作
- ボールがブロックに当たるとブロックが消え、10点加算
- 得点は画面右上に表示
- ボールが下に落ちるとゲームオーバー
- ゲームオーバー時はRキーでリスタート

## ファイル構成
- block_breaking_game.py : ゲーム本体
- myenv/ : Python仮想環境

## 必要環境
- Python 3.x
- pygame

## ライセンス
MIT
