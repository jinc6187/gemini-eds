"""Foundry Velox EDS Post-Processing Studio — 통합 런처 (성대 GUI 스타일 마법사 + 전문가 6탭)"""
from __future__ import annotations
import subprocess
import sys
import tkinter as tk
from tkinter import ttk, messagebox

try:
    import customtkinter as ctk
    HAS_CTK = True
except ImportError:
    HAS_CTK = False


def launch_module(mod_name: str):
    subprocess.Popen([sys.executable, "-m", mod_name])


def main():
    if HAS_CTK:
        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("blue")
        root = ctk.CTk()
        root.title("Foundry Velox EDS Post-Processing Studio")
        root.geometry("760x560")
        root.resizable(False, False)
        root.configure(fg_color="#ffffff")

        ctk.CTkLabel(
            root, text="Foundry Velox EDS Studio",
            font=("Malgun Gothic", 34, "bold"), text_color="#0f172a"
        ).pack(pady=(65, 6))

        ctk.CTkLabel(
            root, text="SKKU-STEM Wizard UX  +  Velox Post Quant/Interface/Structure Engine",
            font=("Malgun Gothic", 14), text_color="#64748b"
        ).pack(pady=(0, 36))

        card = ctk.CTkFrame(root, fg_color="#f8fafc", corner_radius=14, border_width=1, border_color="#e2e8f0")
        card.pack(padx=50, pady=10, fill="x")

        ctk.CTkButton(
            card,
            text="▶  가이드 모드 시작 (Step 1~5 마법사 · 데모 체험 포함)",
            height=52,
            font=("Malgun Gothic", 16, "bold"),
            fg_color="#1f6feb",
            hover_color="#1a5cc8",
            command=lambda: (launch_module("velox_post.app.wizard"), root.destroy()),
        ).pack(padx=28, pady=(24, 12), fill="x")

        ctk.CTkButton(
            card,
            text="⚙  전문가 모드 실행 (6탭 전체 기능 · 구조분할/계면/이력DB/리포트)",
            height=48,
            font=("Malgun Gothic", 15, "bold"),
            fg_color="#0f766e",
            hover_color="#115e59",
            command=lambda: (launch_module("velox_post.app.gui"), root.destroy()),
        ).pack(padx=28, pady=(0, 24), fill="x")

        ctk.CTkLabel(
            root,
            text="※ .emd / .npz 파일 없이도 [데모 데이터로 체험하기]로 즉시 테스트할 수 있습니다.",
            font=("Malgun Gothic", 12), text_color="#64748b"
        ).pack(side="bottom", pady=22)

        root.mainloop()
    else:
        root = tk.Tk()
        root.title("Foundry Velox EDS Post-Processing Studio")
        root.geometry("680x460")
        root.configure(bg="#ffffff")
        frm = ttk.Frame(root, padding=30)
        frm.pack(fill="both", expand=True)
        ttk.Label(frm, text="Foundry Velox EDS Studio", font=("Malgun Gothic", 24, "bold")).pack(pady=(30, 6))
        ttk.Label(frm, text="가이드 모드(단계별 마법사) 또는 전문가 모드(6탭)를 선택하세요.", foreground="gray").pack(pady=(0, 30))
        ttk.Button(frm, text="▶ 가이드 모드 시작 (Step 1~5 마법사)", command=lambda: (launch_module("velox_post.app.wizard"), root.destroy())).pack(fill="x", ipady=10, pady=8)
        ttk.Button(frm, text="⚙ 전문가 모드 실행 (6탭 전체 기능)", command=lambda: (launch_module("velox_post.app.gui"), root.destroy())).pack(fill="x", ipady=10, pady=8)
        root.mainloop()


if __name__ == "__main__":
    main()
