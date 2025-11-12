# リポジトリの目的

- 個人学習用です。(他者に有益な情報は提供していません)

- ローカルにDBコンテナ(PostgreSQL)を作ってみたかったので、SQLAlchemyの復習がてらって感じです。

- dockerの基本操作の練習も兼ねています。

## アプリの実行方法

1. Dockerが使える環境を用意してください。
2. compose時には.envを使うので.env.sampleを参考にご自身で.envをディレクトリ上に用意してください。

3. powershellでdocker-compose.ymlがあるディレクトリまで移動し、以下を実行してください。

   ```powershell
   docker compose up -d
   ```

4. アプリを起動してください。

   ```python
   flask --app app:app run
   ```

5. 補足説明
   このコードではアプリ初回起動時にusersテーブルを作成しています。
   本番想定ならAlembicを使うことが推奨されますので、初版ではこの状態ですが随時追加していく予定です。
