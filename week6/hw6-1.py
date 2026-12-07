def validate_input(user_str):
    # 1. 先嘗試轉成浮點數，若失敗代表連數字都不是 (例如: "apple")
    try:
        val_float = float(user_str)
    except ValueError:
        raise ValueError("Error: please enter a number")
    
    # 2. 能轉成浮點數後，嘗試直接將原字串轉成整數，若失敗代表它是小數 (例如: "30.5")
    try:
        val_int = int(user_str)
    except ValueError:
        raise ValueError("Error: please enter an integer")
    
    # 3. 檢查整數是否在 0 ~ 50 的範圍內
    if not (0 <= val_int <= 50):
        raise ValueError("Error: number out of range")
        
    return val_int

def main():
    guess_count = 0  
    try:
        target_str = input().strip()
        try:
            target = validate_input(target_str)
        except ValueError as e:
            print(e)
        else:
            while True:
                try:
                    guess_str = input().strip()
                except EOFError:
                    break  
                # 只要進入猜測階段並讀取輸入，無論輸入是否合法都要計入猜測次數
                guess_count += 1
                
                try:
                    guess = validate_input(guess_str)
                except ValueError as e:
                    # 猜測輸入格式或範圍錯誤，印出錯誤並繼續下一輪猜測
                    print(e)
                else:
                    if guess < target:
                        print("You are too low!")
                    elif guess > target:
                        print("You are too high!")
                    else:
                        print("You got it!")
                        break
    finally:
        print(f"You guessed {guess_count} times.")

if __name__ == "__main__":
    main()