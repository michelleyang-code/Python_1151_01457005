import sys
from PyQt6.QtWidgets import (
    QApplication,
    QButtonGroup,
    QLabel,
    QMessageBox,
    QPushButton,
    QRadioButton,
    QVBoxLayout,
    QWidget,
)

QUESTIONS = [
    {
        "question": "Python程式語言的名字是怎麼來的？",
        "options": [
            "A. 創辦人養了一隻寵物蛇",
            "B. 縮排看起來像蛇在爬行",
            "C. 因為貪吃蛇很好玩",
            "D. 創辦人的名字",
        ],
        "answer": 2,
    },
    {
        "question": "吃咖哩飯的時候要拌嗎？",
        "options": [
            "A. 拌",
            "B. 不拌",
            "C. 看心情",
            "D. 咖哩不好吃",
        ],
        "answer": 1,
    },
    {
        "question": "早八課的鬧鐘響了怎麼辦？",
        "options": [
            "A. 直接起床是個狠人",
            "B. 忽略它繼續睡我的",
            "C. 不要學分了",
            "D. 起床重睡",
        ],
        "answer": 3,
    },
    {
        "question": "期中考考爆了該怎麼辦？",
        "options": [
            "A. 菜菜撈撈",
            "B. 跳工學院海堤",
            "C. 都怪基隆的天氣",
            "D. 重修舊好",
        ],
        "answer": 0,
    },
    {
        "question": "想不到問題了看運氣吧",
        "options": [
            "A. 歐皇是你",
            "B. 答案",
            "C. 其實這個才是答案",
            "D. python好難",
        ],
        "answer": 3,
    },
]

POINTS_PER_QUESTION = 20

class QuizApp(QWidget):

    def __init__(self) -> None:
        super().__init__()
        self.current_index = 0
        self.correct_count = 0

        self.setWindowTitle("Python 選擇題測驗")
        self.setFixedSize(460, 320)

        self._build_ui()
        self._load_question()

    def _build_ui(self) -> None:
        self.layout = QVBoxLayout()
        self.layout.setContentsMargins(20, 20, 20, 20)
        self.layout.setSpacing(10)

        self.progress_label = QLabel()
        self.question_label = QLabel()
        self.question_label.setWordWrap(True)

        self.layout.addWidget(self.progress_label)
        self.layout.addWidget(self.question_label)

        self.option_group = QButtonGroup(self)
        self.option_buttons: list[QRadioButton] = []
        for idx in range(4):
            radio = QRadioButton()
            self.option_group.addButton(radio, idx)
            self.option_buttons.append(radio)
            self.layout.addWidget(radio)

        self.result_label = QLabel()
        self.result_label.hide()
        self.layout.addWidget(self.result_label)
        self.layout.addStretch()

        self.next_button = QPushButton("下一題")
        self.next_button.clicked.connect(self.next_question)
        self.layout.addWidget(self.next_button)

        self.restart_button = QPushButton("重新開始")
        self.restart_button.clicked.connect(self.restart_quiz)
        self.layout.addWidget(self.restart_button)

        self.setLayout(self.layout)

    def _clear_selection(self) -> None:
        self.option_group.setExclusive(False)
        for btn in self.option_buttons:
            btn.setChecked(False)
        self.option_group.setExclusive(True)

    def _load_question(self) -> None:
        total = len(QUESTIONS)
        q_data = QUESTIONS[self.current_index]

        self.progress_label.setText(f"第 {self.current_index + 1} 題 / 共 {total} 題")
        self.question_label.setText(q_data["question"])
        self.question_label.show()

        for btn, opt_text in zip(self.option_buttons, q_data["options"]):
            btn.setText(opt_text)
            btn.show()

        self._clear_selection()
        self.result_label.hide()
        self.next_button.show()
        self.next_button.setText(
            "完成測驗" if self.current_index == total - 1 else "下一題"
        )

    def next_question(self) -> None:
        selected_id = self.option_group.checkedId()
        if selected_id == -1:
            QMessageBox.warning(self, "提示", "請先選擇一個答案再進入下一題！")
            return

        if selected_id == QUESTIONS[self.current_index]["answer"]:
            self.correct_count += 1

        self.current_index += 1
        if self.current_index < len(QUESTIONS):
            self._load_question()
        else:
            self._show_result()

    def _show_result(self) -> None:
        total = len(QUESTIONS)
        wrong_count = total - self.correct_count
        score = self.correct_count * POINTS_PER_QUESTION
        max_score = total * POINTS_PER_QUESTION

        self.progress_label.setText("測驗完成！")
        self.question_label.hide()
        for btn in self.option_buttons:
            btn.hide()
        self.next_button.hide()

        self.result_label.setText(
            f"總分：{score} / {max_score}\n"
            f"答對題數：{self.correct_count}\n"
            f"答錯題數：{wrong_count}"
        )
        self.result_label.show()

    def restart_quiz(self) -> None:
        self.current_index = 0
        self.correct_count = 0
        self._load_question()

def main() -> None:
    app = QApplication(sys.argv)
    window = QuizApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
