from PyQt6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
)

app = QApplication([])#啟動 PyQt6
window = QWidget()

label1 = QLabel("第一個數字：")
input1 = QLineEdit()
label2 = QLabel("第二個數字：")
input2 = QLineEdit()

btn_add = QPushButton("+")
btn_sub = QPushButton("-")
btn_mul = QPushButton("×")
btn_div = QPushButton("÷")

result_label = QLabel("計算結果：")
btn_clear = QPushButton("清除")

def calculate(op):
    try:
        num1 = float(input1.text())
        num2 = float(input2.text())
    except ValueError:
        result_label.setText("輸入錯誤：請輸入數字")
        return

    if op == "+":
        ans = num1 + num2
    elif op == "-":
        ans = num1 - num2
    elif op == "*":
        ans = num1 * num2
    elif op == "/":
        if num2 == 0:
            result_label.setText("錯誤：除數不能為 0")
            return
        ans = num1 / num2

    result_label.setText(f"計算結果：{ans}")

def clear_all():
    input1.clear()
    input2.clear()
    result_label.setText("計算結果：")

btn_add.clicked.connect(lambda: calculate("+"))
btn_sub.clicked.connect(lambda: calculate("-"))
btn_mul.clicked.connect(lambda: calculate("*"))
btn_div.clicked.connect(lambda: calculate("/"))
btn_clear.clicked.connect(clear_all)

layout = QVBoxLayout()
for w in [label1, input1, label2, input2, btn_add, btn_sub, btn_mul, btn_div, result_label, btn_clear]:
    layout.addWidget(w)#把 10 個元件寫進QVBoxLayout

window.setLayout(layout)
window.show()
app.exec()