class Quiz:
    def __init__(self, question, choices, answer):  # init -> __init__으로 수정
        self.question = question
        self.choices = choices
        self.answer = answer

    def display(self, number=None):
        print("-" * 40)
        if number is not None:
            print(f"[문제 {number}]")
        print(self.question)
        print()

        for idx, choice in enumerate(self.choices, start=1):
            print(f"{idx}. {choice}")
        print()

    def is_correct(self, user_answer):
        return user_answer == self.answer

    def to_dict(self):
        return {
            "question": self.question,
            "choices": self.choices,
            "answer": self.answer
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["question"],
            data["choices"],
            data["answer"]
        )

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
    # 퀴즈 객체들을 담을 리스트를 미리 만들어둡니다.
    quizzes = []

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