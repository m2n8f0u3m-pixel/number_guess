import random


def main():
    answer = random.randint(1, 100)
    attempts = 0

    print("数当てゲームへようこそ！")
    print("1～100の数字を当ててください。")

    while True:
        guess_str = input("数字を入力してください: ").strip()

        if not guess_str.isdigit():
            print("1～100の整数を入力してください。")
            continue

        guess = int(guess_str)
        if not 1 <= guess <= 100:
            print("1～100の範囲で入力してください。")
            continue

        attempts += 1

        if guess < answer:
            print("もっと大きい")
        elif guess > answer:
            print("もっと小さい")
        else:
            print(f"正解！ {attempts}回で当たりました。")
            break


if __name__ == "__main__":
    main()
