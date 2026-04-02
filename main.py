import json
import os

class Quiz:
    def __init__(self, question, choices, answer):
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

def create_default_quizzes():
    return [
        Quiz(
            "Python의 창시자는 누구인가요?",
            ["Guido van Rossum", "Linus Torvalds", "James Gosling", "Dennis Ritchie"],
            1
        ),
        Quiz(
            "정수형 자료형은 무엇인가요?",
            ["str", "bool", "int", "list"],
            3
        ),
        Quiz(
            "리스트(list)를 만들 때 사용하는 기호는 무엇인가요?",
            ["()", "{}", "[]", "<>"],
            3
        ),
        Quiz(
            "조건에 따라 다른 동작을 수행할 때 사용하는 문장은 무엇인가요?",
            ["for", "while", "if", "def"],
            3
        ),
        Quiz(
            "함수를 정의할 때 사용하는 키워드는 무엇인가요?",
            ["func", "define", "class", "def"],
            4
        ),
        Quiz(
            "반복 횟수가 정해져 있을 때 자주 사용하는 반복문은 무엇인가요?",
            ["if", "for", "try", "class"],
            2
        )
    ]

class QuizGame:
    def __init__(self):
        self.state_file = "state.json"
        self.quizzes = []
        self.best_score = None
        self.load_state()

    def load_state(self):
        if not os.path.exists(self.state_file):
            self.quizzes = create_default_quizzes()
            self.best_score = None
            print("📂 저장된 파일이 없어 기본 퀴즈로 시작합니다.\n")
            return

        try:
            with open(self.state_file, "r", encoding="utf-8") as file:
                data = json.load(file)

            quiz_data = data.get("quizzes", [])
            self.quizzes = [Quiz.from_dict(item) for item in quiz_data]
            self.best_score = data.get("best_score", None)

            if not self.quizzes:
                self.quizzes = create_default_quizzes()

            print(f"📂 저장된 데이터를 불러왔습니다. (퀴즈 {len(self.quizzes)}개)\n")

        except (json.JSONDecodeError, KeyError, TypeError):
            print("⚠️ state.json 파일이 손상되어 기본 퀴즈 데이터로 복구합니다.\n")
            self.quizzes = create_default_quizzes()
            self.best_score = None
            self.save_state()

        except OSError:
            print("⚠️ 파일을 읽는 중 오류가 발생했습니다. 기본 퀴즈로 시작합니다.\n")
            self.quizzes = create_default_quizzes()
            self.best_score = None

    def save_state(self):
        data = {
            "quizzes": [quiz.to_dict() for quiz in self.quizzes],
            "best_score": self.best_score
        }

        try:
            with open(self.state_file, "w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
        except OSError:
            print("⚠️ 데이터를 저장하는 중 오류가 발생했습니다.")

    def show_menu(self):
        print("=" * 40)
        print("        🎯 나만의 퀴즈 게임 🎯")
        print("=" * 40)
        print("1. 퀴즈 풀기")
        print("2. 퀴즈 추가")
        print("3. 퀴즈 목록")
        print("4. 점수 확인")
        print("5. 종료")
        print("=" * 40)

    def get_number_input(self, prompt, min_value, max_value):
        while True:
            try:
                raw = input(prompt).strip()
            except (KeyboardInterrupt, EOFError):
                print("\n⚠️ 입력이 중단되었습니다. 현재 상태를 저장하고 종료합니다.")
                self.save_state()
                raise SystemExit

            if raw == "":
                print("⚠️ 입력이 비어 있습니다. 다시 입력하세요.\n")
                continue

            try:
                value = int(raw)
            except ValueError:
                print("⚠️ 숫자를 입력해야 합니다.\n")
                continue

            if value < min_value or value > max_value:
                print(f"⚠️ {min_value}~{max_value} 사이의 숫자를 입력하세요.\n")
                continue

            return value

    def get_non_empty_input(self, prompt):
        while True:
            try:
                text = input(prompt).strip()
            except (KeyboardInterrupt, EOFError):
                print("\n⚠️ 입력이 중단되었습니다. 현재 상태를 저장하고 종료합니다.")
                self.save_state()
                raise SystemExit

            if text == "":
                print("⚠️ 빈 입력은 허용되지 않습니다. 다시 입력하세요.\n")
                continue

            return text

    def show_quiz_list(self):
        if not self.quizzes:
            print("📭 등록된 퀴즈가 없습니다.\n")
            return

        print(f"\n📋 등록된 퀴즈 목록 (총 {len(self.quizzes)}개)\n")
        print("-" * 40)

        for idx, quiz in enumerate(self.quizzes, start=1):
            print(f"[{idx}] {quiz.question}")

        print("-" * 40)
        print()

    def show_best_score(self):
        if self.best_score is None:
            print("🏆 아직 퀴즈를 풀지 않아 최고 점수가 없습니다.\n")
            return

        total = len(self.quizzes)
        percent = int((self.best_score / total) * 100) if total > 0 else 0

        print(f"🏆 최고 점수: {percent}점 ({total}문제 중 {self.best_score}문제 정답)\n")

    def play_quiz(self):
        if not self.quizzes:
            print("📭 등록된 퀴즈가 없습니다.\n")
            return

        print(f"\n📝 퀴즈를 시작합니다! (총 {len(self.quizzes)}문제)\n")

        correct_count = 0

        for idx, quiz in enumerate(self.quizzes, start=1):
            quiz.display(idx)
            user_answer = self.get_number_input("정답 입력 (1-4): ", 1, 4)

            if quiz.is_correct(user_answer):
                print("✅ 정답입니다!\n")
                correct_count += 1
            else:
                print(f"❌ 오답입니다. 정답은 {quiz.answer}번입니다.\n")

        score_percent = int((correct_count / len(self.quizzes)) * 100)

        print("=" * 40)
        print(f"🏆 결과: {len(self.quizzes)}문제 중 {correct_count}문제 정답! ({score_percent}점)")

        if self.best_score is None or correct_count > self.best_score:
            self.best_score = correct_count
            self.save_state()
            print("🎉 새로운 최고 점수입니다!")
        else:
            print(f"최고 기록({self.best_score}문제 정답)은 갱신되지 않았습니다.")

        print("=" * 40)
        print()

    def add_quiz(self):
        print("\n📌 새로운 퀴즈를 추가합니다.\n")

        question = self.get_non_empty_input("문제를 입력하세요: ")

        choices = []
        for i in range(1, 5):
            choice_text = self.get_non_empty_input(f"선택지 {i}: ")
            choices.append(choice_text)

        answer = self.get_number_input("정답 번호 (1-4): ", 1, 4)

        new_quiz = Quiz(question, choices, answer)
        self.quizzes.append(new_quiz)
        self.save_state()

        print("\n✅ 퀴즈가 추가되었습니다!\n")

    def run(self):
        while True:
            self.show_menu()
            choice = self.get_number_input("선택: ", 1, 5)

            if choice == 1:
                self.play_quiz()
            elif choice == 2:
                self.add_quiz()
            elif choice == 3:
                self.show_quiz_list()
            elif choice == 4:
                self.show_best_score()
            elif choice == 5:
                self.save_state()
                print("📂 데이터를 저장하고 프로그램을 종료합니다.")
                break

def main():
    try:
        game = QuizGame()
        game.run()
    except SystemExit:
        # 프로그램 내부에서 raise SystemExit를 호출했을 때 조용히 종료됩니다.
        pass

if __name__ == "__main__":
    main()