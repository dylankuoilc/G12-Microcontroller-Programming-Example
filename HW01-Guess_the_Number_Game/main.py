import random

def guess_the_number():
    """
    猜數字遊戲 (Guess the Number Game)

    這個函式包含了遊戲的主要邏輯：
    1.  產生一個秘密數字。
    2.  透過一個無限迴圈來持續接收玩家的猜測。
    3.  檢查玩家的輸入是否為有效的數字。
    4.  比對猜測與秘密數字，並給予提示。
    5.  猜對後結束遊戲。
    """

    # 步驟一：電腦隨機產生 1 到 100 之間的秘密數字
    secret_number = random.randint(1, 100)
    
    print("="*30)
    print("   歡迎來到猜數字遊戲！")
    print("="*30)
    print("我已經想好一個 1 到 100 之間的整數了，你猜得到嗎？\n")

    # 步驟二：使用 while 迴圈讓玩家可以重複猜測
    while True:
        try:
            # 讓玩家輸入猜測的數字
            guess_str = input("請輸入你的猜測：")
            
            # 將輸入的字串轉換為整數
            guess = int(guess_str)

        except ValueError:
            # 如果輸入的不是數字 (例如：文字、空白)，會觸發 ValueError
            # 提醒玩家後，使用 continue 跳過這次迴圈，重新要求輸入
            print(f"「{guess_str}」不是一個有效的數字，請重新輸入。\n")
            continue

        # 步驟三：比對數字並提供提示
        if guess < secret_number:
            print("太小了！再試一次。\n")
        elif guess > secret_number:
            print("太大了！再試一次。\n")
        else:
            # 如果不大也不小，那就是猜對了
            print(f"🎉 恭喜猜對了！秘密數字就是 {secret_number}！")
            
            # 猜對後，使用 break 來跳出 while 迴圈，結束遊戲
            break

# --- 程式執行入口 ---
# 這是 Python 的一個好習慣，確保當這個檔案被直接執行時，
# 下方的程式碼才會被觸發。
if __name__ == "__main__":
    guess_the_number()
