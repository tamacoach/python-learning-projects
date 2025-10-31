import random

def select_difficulty():
    print("\n=== 난이도 선택 ===")
    print("1. 쉬움 (1-50, 15번 기회)")
    print("2. 보통 (1-100, 10번 기회)")
    print("3. 어려움 (1-200, 7번 기회)")

    while True:
        choice = input("\n난이도를 선택하세요 (1-3): ")
        if choice == '1':
            return 50, 15, "쉬움"
        elif choice == '2':
            return 100, 10, "보통"
        elif choice == '3':
            return 200, 7, "어려움"
        else:
            print("1, 2, 3 중에서 선택해주세요!")

def play_game():
    print("=== 숫자 맞추기 게임 ===")

    # 난이도 선택
    max_number, max_attempts, difficulty = select_difficulty()

    print(f"\n난이도: {difficulty}")
    print(f"1부터 {max_number} 사이의 숫자를 맞춰보세요!")

    # 랜덤 숫자 생성
    secret_number = random.randint(1, max_number)
    attempts = 0

    while attempts < max_attempts:
        try:
            guess = int(input(f"\n시도 {attempts + 1}/{max_attempts} - 숫자를 입력하세요 (1-{max_number}): "))

            if guess < 1 or guess > max_number:
                print(f"1부터 {max_number} 사이의 숫자를 입력해주세요!")
                continue

            attempts += 1

            if guess == secret_number:
                print(f"\n🎉 정답입니다! {attempts}번 만에 맞추셨네요!")
                print(f"정답은 {secret_number}이었습니다.")
                return True
            elif guess < secret_number:
                print("⬆️ 더 큰 숫자입니다!")
            else:
                print("⬇️ 더 작은 숫자입니다!")

        except ValueError:
            print("올바른 숫자를 입력해주세요!")

    print(f"\n😢 게임 오버! 정답은 {secret_number}이었습니다.")
    return False

def main():
    while True:
        play_game()

        play_again = input("\n다시 플레이하시겠습니까? (y/n): ").lower()
        if play_again != 'y':
            print("게임을 종료합니다. 즐거우셨나요?")
            break

if __name__ == "__main__":
    main()
