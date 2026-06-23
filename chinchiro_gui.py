import random
import tkinter as tk
from tkinter import messagebox


class ChinchiroApp:

    def __init__(self, root):
        self.root = root
        self.root.title("チンチロリン Game")
        self.root.geometry("400x450")
        self.root.configure(bg="#2c3e50")  # シックな背景色

        # タイトルラベル
        self.title_label = tk.Label(
            root,
            text="🎲 チンチロリン 🎲",
            font=("Helvetica", 24, "bold"),
            bg="#2c3e50",
            fg="#ecf0f1",
        )
        self.title_label.pack(pady=20)

        # サイコロ表示エリア
        self.dice_frame = tk.Frame(root, bg="#2c3e50")
        self.dice_frame.pack(pady=20)

        self.dice_labels = []
        for _ in range(3):
            lbl = tk.Label(
                self.dice_frame,
                text="？",
                font=("Helvetica", 32, "bold"),
                width=3,
                height=1,
                bg="#34495e",
                fg="#ffffff",
                relief="raised",
                bd=3,
            )
            lbl.pack(side=tk.LEFT, padx=10)
            self.dice_labels.append(lbl)

        # 結果表示エリア
        self.result_label = tk.Label(
            root,
            text="ボタンを押してサイコロを振ろう！",
            font=("MS Gothic", 16, "bold"),
            bg="#2c3e50",
            fg="#f1c40f",
        )
        self.result_label.pack(pady=20)

        # 振り出しボタン
        self.roll_button = tk.Button(
            root,
            text="サイコロを振る",
            font=("MS Gothic", 14, "bold"),
            bg="#e74c3c",
            fg="white",
            activebackground="#c0392b",
            activeforeground="white",
            command=self.animate_dice,
            padx=20,
            pady=10,
        )
        self.roll_button.pack(pady=20)

    def animate_dice(self, count=0):
        """サイコロが回転しているようなアニメーション演出"""
        self.roll_button.config(state=tk.DISABLED)  # 連打防止

        # ランダムな目を一時的に表示
        temp_dice = [random.randint(1, 6) for _ in range(3)]
        for i, num in enumerate(temp_dice):
            self.dice_labels[i].config(text=str(num))

        if count < 10:  # 10回パラパラと目を切り替える
            self.root.after(80, self.animate_dice, count + 1)
        else:
            self.play_game()

    def play_game(self):
        """最終的な出目を決定して役を判定"""
        # 5%の確率でしょんべん
        if random.random() < 0.05:
            for lbl in self.dice_labels:
                lbl.config(text="❌", bg="#7f8c8d")
            self.result_label.config(
                text="しょんべん（場外負け！）", fg="#e74c3c"
            )
        else:
            # 本番の出目
            dice = [random.randint(1, 6) for _ in range(3)]
            dice.sort()

            # サイコロ表示の更新
            for i, num in enumerate(dice):
                self.dice_labels[i].config(text=str(num), bg="#34495e")

            # 役判定
            hand_name = self.judge_hand(dice)
            self.result_label.config(text=f"結果：{hand_name}", fg="#2ecc71")

        self.roll_button.config(state=tk.NORMAL)  # ボタンを有効化に戻す

    def judge_hand(self, dice):
        """出目から役を判定"""
        d1, d2, d3 = dice

        if dice == [1, 1, 1]:
            return "ピンゾロ（最強役！）"
        if d1 == d2 == d3:
            return f"{d1}のゾロ目"
        if dice == [4, 5, 6]:
            return "シゴロ（大勝ち）"
        if dice == [1, 2, 3]:
            return "ヒフミ（大負け）"

        if d1 == d2:
            return f"{d3}の目"
        if d2 == d3:
            return f"{d1}の目"

        return "目なし"


# アプリケーションの起動
if __name__ == "__main__":
    root = tk.Tk()
    app = ChinchiroApp(root)
    root.mainloop()
