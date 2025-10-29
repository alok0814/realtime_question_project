import time

def call_qwen_api_mock(image_file, audio_file):
    """
    Qwen-Omni APIの「ふり」をする関数。
    本当はここでネットワーク通信が発生する。
    """
    print(f"[APIシミュレーション] '{image_file}' と '{audio_file}' を受信中...")

    # APIが処理している「ふり」として3秒待つ
    time.sleep(3) 

    # 本物のAPIなら、AIが映像と音声を分析して質問を考える
    # ここでは、ダミーの質問を返す
    dummy_question = "（ダミー質問）先生、その板書の内容と、さっきの説明はどう関係していますか？"

    print("[APIシミュレーション] 質問の生成が完了しました。")
    return dummy_question