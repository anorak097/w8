"""Teachable Machine + Arduino 互動介面
安裝:pip install tensorflow tf_keras opencv-python pillow pyserial
"""
import time
import tkinter as tk
from tkinter import ttk, filedialog, messagebox

import cv2
import numpy as np
import serial
from serial.tools import list_ports
from PIL import Image, ImageOps, ImageTk
from tf_keras.models import load_model


class App:
    def __init__(self, root):
        self.root = root
        root.title("視覺辨識專案")
        self.model = self.ser = self.cam = None
        self.labels = []
        self.current = None
        self.angles = []

        bar = ttk.Frame(root, padding=8)
        bar.pack(fill="x")
        ttk.Button(bar, text="載入模型", command=self.load).pack(side="left")
        self.port = ttk.Combobox(bar, width=14, state="readonly",
                                 postcommand=self.refresh)
        self.port.pack(side="left", padx=4)
        ttk.Button(bar, text="連接 Arduino", command=self.connect).pack(side="left")
        ttk.Button(bar, text="開/關鏡頭", command=self.toggle_cam).pack(side="left", padx=4)
        ttk.Button(bar, text="匯入圖片", command=self.open_image).pack(side="left")
        self.view = ttk.Label(root, text="請先載入模型", anchor="center")
        self.view.pack(padx=8)
        self.result = ttk.Label(root, text="—", font=("", 24, "bold"))
        self.result.pack()
        self.table = ttk.Frame(root)
        self.table.pack()
        self.log = tk.Listbox(root, height=6)
        self.log.pack(fill="x", padx=8, pady=8)
        self.refresh()
        self.tick()

    def say(self, text):
        self.log.insert(0, time.strftime("%H:%M:%S ") + text)
        self.log.delete(100, "end")

    def refresh(self):
        self.port["values"] = [p.device for p in list_ports.comports()]

    def load(self):
        h5 = filedialog.askopenfilename(title="選 keras_model.h5",
                                        filetypes=[("Keras", "*.h5")])
        if not h5:
            return
        txt = filedialog.askopenfilename(title="選 labels.txt",
                                         filetypes=[("Labels", "*.txt")])
        if not txt:
            return
        try:
            self.model = load_model(h5, compile=False)
            with open(txt, encoding="utf-8") as f:
                # 每行格式為「0 類別名」
                self.labels = [l.strip().split(" ", 1)[-1] for l in f if l.strip()]
            self.build_table()
            self.current = None
            self.say("模型載入完成")
        except Exception as e:
            messagebox.showerror("模型載入失敗", str(e))

    def connect(self):
        try:
            if self.ser:
                self.ser.close()
            self.ser = serial.Serial(self.port.get(), 115200, timeout=0.1,
                                     write_timeout=0.5)
            self.say("已連接 " + self.port.get())
        except Exception as e:
            self.ser = None
            messagebox.showerror("連接失敗", str(e))

    def send(self, msg):
        if self.ser:
            try:
                self.ser.write((msg + "\n").encode())
            except serial.SerialException as e:
                self.ser = None
                self.say(f"序列埠中斷:{e}")

    def build_table(self):
        for w in self.table.winfo_children():
            w.destroy()
        self.angles = []
        n = len(self.labels)

        box = ttk.LabelFrame(self.table, text=" 馬達設定 ", padding=(16, 8))
        box.pack(fill="x", pady=8)
        box.columnconfigure(1, minsize=180)
        for col, title in enumerate(("編號", "類別", "馬達角度", "動作")):
            ttk.Label(box, text=title, font=("", 10, "bold")).grid(
                row=0, column=col, padx=12, pady=(0, 4), sticky="w")
        ttk.Separator(box).grid(row=1, columnspan=4, sticky="ew", pady=4)

        for i, name in enumerate(self.labels):
            if n == 2:
                default = "90" if i == 0 else ""
            elif "背景" in name or "background" in name.lower():
                default = ""
            else:
                default = str(round(30 + i * 150 / max(n - 1, 1)))
            var = tk.StringVar(value=default)
            state = tk.Label(box, width=8)

            def update(*_, var=var, state=state):
                t = var.get().strip()
                ok = t.isdigit() and int(t) <= 180
                state.config(text="通過" if ok else "拒絕", fg="white",
                             bg="#2e7d32" if ok else "#c62828")

            var.trace_add("write", update)
            row = i + 2
            ttk.Label(box, text=i + 1).grid(row=row, column=0, padx=12, sticky="w")
            ttk.Label(box, text=name).grid(row=row, column=1, padx=12, sticky="w")
            ttk.Spinbox(box, from_=0, to=180, increment=5, textvariable=var,
                        width=7, justify="center").grid(row=row, column=2, padx=12, pady=3)
            state.grid(row=row, column=3, padx=12)
            update()
            self.angles.append(var)

        ttk.Label(box, text="角度範圍 0~180,留空代表拒絕", foreground="gray").grid(
            row=n + 2, columnspan=4, pady=(8, 0))

    def press(self):
        k = self.current
        text = self.angles[k].get().strip() if k is not None else ""
        if text.isdigit() and int(text) <= 180:
            self.send("A" + text)
            self.say(f"通過:{self.labels[k]},轉到 {text} 度")
        else:
            self.send("N")
            self.say("拒絕")

    def toggle_cam(self):
        if self.cam:
            self.cam.release()
            self.cam = None
            self.current = None
            return
        self.cam = cv2.VideoCapture(0)
        if not self.cam.isOpened():
            self.cam = None
            messagebox.showerror("鏡頭", "無法開啟視訊鏡頭")

    def open_image(self):
        path = filedialog.askopenfilename(
            filetypes=[("圖片", "*.jpg *.jpeg *.png *.bmp")])
        if not path:
            return
        if self.cam:
            self.toggle_cam()
        img = Image.open(path).convert("RGB")
        self.show(img)
        self.classify(img)

    def show(self, img):
        preview = img.copy()
        preview.thumbnail((560, 420))
        self.photo = ImageTk.PhotoImage(preview)
        self.view.config(image=self.photo, text="")

    def classify(self, img):
        self.current = None
        if not self.model:
            self.result.config(text="尚未載入模型")
            return
        x = np.asarray(ImageOps.fit(img, (224, 224)), np.float32) / 127.5 - 1
        p = self.model(x[None], training=False).numpy()[0]
        k = int(np.argmax(p))
        if k >= len(self.labels):
            return
        self.result.config(text=f"{self.labels[k]}  {p[k]:.0%}")
        if p[k] >= 0.8:
            self.current = k

    def read_serial(self):
        try:
            while self.ser and self.ser.in_waiting:
                msg = self.ser.readline().decode(errors="ignore").strip()
                if msg == "BTN":
                    self.press()
        except serial.SerialException as e:
            self.ser = None
            self.say(f"序列埠中斷:{e}")

    def tick(self):
        self.read_serial()
        if self.cam:
            ok, frame = self.cam.read()
            if ok:
                img = Image.fromarray(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
                self.show(img)
                self.classify(img)
        self.root.after(60, self.tick)

    def close(self):
        if self.cam:
            self.cam.release()
        if self.ser:
            self.ser.close()
        self.root.destroy()


if __name__ == "__main__":
    root = tk.Tk()
    app = App(root)
    root.protocol("WM_DELETE_WINDOW", app.close)
    root.mainloop()
