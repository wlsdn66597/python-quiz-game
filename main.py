def show_menu():
    print("=" * 40)
    print("        🎯 나만의 퀴즈 게임 🎯")
    print("=" * 40)
    print("1. 퀴즈 풀기")
    print("2. 퀴즈 추가")
    print("3. 퀴즈 목록")
    print("4. 점수 확인")
    print("5. 종료")
    print("=" * 40)

def get_menu_input():
    while True:
        raw = input("선택: ").strip()
        if raw == "":
            print("⚠️ 입력이 비어 있습니다. 1~5를 입력하세요.\n")
            continue

        try:
            value = int(raw)
        except ValueError:
            print("⚠️ 잘못된 입력입니다. 숫자를 입력하세요.\n")
            continue

        if value < 1 or value > 5:
            print("⚠️ 잘못된 입력입니다. 1~5 사이의 숫자를 입력하세요.\n")
            continue

        return value

def main():
    while True:
        show_menu()
        choice = get_menu_input()

        if choice == 1:
            print("퀴즈 풀기 기능은 아직 구현 전입니다.\n")
        elif choice == 2:
            print("퀴즈 추가 기능은 아직 구현 전입니다.\n")
        elif choice == 3:
            print("퀴즈 목록 기능은 아직 구현 전입니다.\n")
        elif choice == 4:
            print("점수 확인 기능은 아직 구현 전입니다.\n")
        elif choice == 5:
            print("프로그램을 종료합니다.")
            break

if __name__ == "__main__":
    main()