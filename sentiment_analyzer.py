"""Arabic comment sentiment analyzer using a simple positive/negative word lexicon."""
import re
import tkinter as tk
from tkinter import messagebox

POSITIVE_WORDS = {
    "رائع", "رائعة", "ممتاز", "ممتازة", "جميل", "جميلة", "أحب", "احب", "سعيد", "سعيدة",
    "مفيد", "مفيدة", "مبدع", "مبدعة", "شكرا", "شكراً", "مميز", "مميزة", "جيد", "جيدة",
    "ممتعة", "ناجح", "ناجحة", "أفضل", "حلو", "حلوة", "Amazing", "great", "good", "love",
}
NEGATIVE_WORDS = {
    "سيئ", "سيئة", "سيء", "أكره", "اكره", "حزين", "حزينة", "فاشل", "فاشلة", "ممل",
    "مملة", "رديء", "رديئة", "ضعيف", "ضعيفة", "مزعج", "مزعجة", "سيء", "متعب", "متعبة",
    "للأسف", "للأسف", "كريه", "كريهة", "بطيء", "بطيئة", "bad", "hate", "awful", "poor",
}


def analyze_sentiment(text):
    """Count matching positive and negative words and return label plus token matches."""
    words = re.findall(r"[\w\u0600-\u06FF]+", text.lower(), flags=re.UNICODE)
    if not words:
        raise ValueError("اكتب تعليقاً يحتوي على كلمات أولاً.")
    positives = [word for word in words if word in {w.lower() for w in POSITIVE_WORDS}]
    negatives = [word for word in words if word in {w.lower() for w in NEGATIVE_WORDS}]
    score = len(positives) - len(negatives)
    if score > 0:
        label = "إيجابي"
    elif score < 0:
        label = "سلبي"
    else:
        label = "محايد"
    return label, score, positives, negatives


class SentimentApp:
    def __init__(self, root):
        self.root = root
        root.title("نظام تحليل المشاعر في التعليقات")
        root.geometry("650x540")
        root.minsize(520, 460)
        root.configure(bg="#f3f6fb")

        tk.Label(root, text="تحليل المشاعر في التعليقات", font=("Arial", 21, "bold"),
                 bg="#f3f6fb", fg="#183153").pack(pady=(22, 7))
        tk.Label(root, text="اكتب تعليقاً لمعرفة ما إذا كان إيجابياً أو سلبياً أو محايداً",
                 font=("Arial", 11), bg="#f3f6fb", fg="#53657d").pack(pady=(0, 15))

        self.text_box = tk.Text(root, height=8, wrap="word", font=("Arial", 13),
                                relief="solid", bd=1, padx=10, pady=10)
        self.text_box.pack(fill="both", expand=True, padx=28, pady=8)
        self.text_box.insert("1.0", "اكتب التعليق هنا...")
        self.text_box.bind("<FocusIn>", self.clear_placeholder)

        tk.Button(root, text="حلّل التعليق", command=self.analyze, font=("Arial", 12, "bold"),
                  bg="#2563eb", fg="white", relief="flat", padx=20, pady=9).pack(pady=13)
        self.result = tk.Label(root, text="النتيجة ستظهر هنا", font=("Arial", 18, "bold"),
                               bg="#f3f6fb", fg="#183153")
        self.result.pack(pady=(5, 3))
        self.details = tk.Label(root, text="", font=("Arial", 11), bg="#f3f6fb", fg="#53657d",
                                wraplength=570, justify="center")
        self.details.pack(pady=(0, 18))

    def clear_placeholder(self, _event=None):
        if self.text_box.get("1.0", "end-1c").strip() == "اكتب التعليق هنا...":
            self.text_box.delete("1.0", "end")

    def analyze(self):
        text = self.text_box.get("1.0", "end-1c").strip()
        try:
            label, score, positives, negatives = analyze_sentiment(text)
        except ValueError as error:
            messagebox.showinfo("تنبيه", str(error))
            return
        colors = {"إيجابي": "#15803d", "سلبي": "#dc2626", "محايد": "#53657d"}
        self.result.configure(text=f"المشاعر: {label}", fg=colors[label])
        pos_text = "، ".join(positives) if positives else "لا توجد"
        neg_text = "، ".join(negatives) if negatives else "لا توجد"
        self.details.configure(text=f"درجة المشاعر: {score}  |  كلمات إيجابية: {pos_text}  |  كلمات سلبية: {neg_text}")


if __name__ == "__main__":
    window = tk.Tk()
    SentimentApp(window)
    window.mainloop()
