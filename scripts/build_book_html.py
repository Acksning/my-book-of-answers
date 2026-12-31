#!/usr/bin/env python3
"""
build_book_html.py — 将个人真实原话 JSON 一键打包为可离线分享的单文件《答案之书》HTML。

用法示例:
  python build_book_html.py --input quotes.json --owner "阿宁" --theme navy --output "阿宁的答案之书.html"
"""

import argparse
import html
import json
import os
import sys


THEMES = {
    "navy": {
        "page_bg": "#F4F1EA",
        "cover_bg": "#151E34",
        "cover_grad": "radial-gradient(ellipse at 30% 20%, rgba(44, 63, 108, 0.55) 0%, rgba(13, 20, 36, 0.88) 76%)",
        "cover_border": "#2C3B60",
        "accent": "#D4AF6A",
        "accent_soft": "rgba(212, 175, 106, 0.72)",
        "btn_bg": "#162038",
        "btn_hover": "#1E2C4D",
        "btn_text": "#F3DEAA",
        "ribbon_top": "#7B2028",
        "ribbon_mid": "#912933",
        "ribbon_bot": "#5E161D",
    },
    "burgundy": {
        "page_bg": "#F5F0E8",
        "cover_bg": "#3A141D",
        "cover_grad": "radial-gradient(ellipse at 30% 20%, rgba(102, 34, 48, 0.55) 0%, rgba(36, 10, 16, 0.90) 76%)",
        "cover_border": "#5D2432",
        "accent": "#DFBC79",
        "accent_soft": "rgba(223, 188, 121, 0.74)",
        "btn_bg": "#3A141D",
        "btn_hover": "#4D1B27",
        "btn_text": "#F5E2B8",
        "ribbon_top": "#1A2947",
        "ribbon_mid": "#22365E",
        "ribbon_bot": "#121D33",
    },
    "linen": {
        "page_bg": "#F3EFE7",
        "cover_bg": "#EAE2D3",
        "cover_grad": "radial-gradient(ellipse at 30% 20%, rgba(255, 252, 245, 0.6) 0%, rgba(220, 210, 192, 0.85) 78%)",
        "cover_border": "#C7B89C",
        "accent": "#7A5D33",
        "accent_soft": "rgba(122, 93, 51, 0.75)",
        "btn_bg": "#2B2620",
        "btn_hover": "#3D362E",
        "btn_text": "#F6EFE2",
        "ribbon_top": "#7B2028",
        "ribbon_mid": "#912933",
        "ribbon_bot": "#5E161D",
    },
    "obsidian": {
        "page_bg": "#F4F1EA",
        "cover_bg": "#18191D",
        "cover_grad": "radial-gradient(ellipse at 30% 18%, rgba(56, 58, 66, 0.45) 0%, rgba(14, 15, 18, 0.95) 78%)",
        "cover_border": "#33363E",
        "accent": "#DFC99E",
        "accent_soft": "rgba(223, 201, 158, 0.72)",
        "btn_bg": "#18191D",
        "btn_hover": "#2A2C33",
        "btn_text": "#F2E5C9",
        "ribbon_top": "#8C222C",
        "ribbon_mid": "#A22B36",
        "ribbon_bot": "#66171E",
    },
    "slate": {
        "page_bg": "#F4F1EA",
        "cover_bg": "#162634",
        "cover_grad": "radial-gradient(ellipse at 30% 20%, rgba(45, 76, 104, 0.55) 0%, rgba(14, 24, 34, 0.93) 78%)",
        "cover_border": "#2D475E",
        "accent": "#D0BA88",
        "accent_soft": "rgba(208, 186, 136, 0.72)",
        "btn_bg": "#162634",
        "btn_hover": "#20364A",
        "btn_text": "#EFE1BE",
        "ribbon_top": "#7B2028",
        "ribbon_mid": "#912933",
        "ribbon_bot": "#5E161D",
    },
}


HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>__PAGE_TITLE__</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@400;500;600;700&display=swap" rel="stylesheet" />
  <style>
    :root {
      --page-bg: __PAGE_BG__;
      --cover-bg: __COVER_BG__;
      --cover-grad: __COVER_GRAD__;
      --cover-border: __COVER_BORDER__;
      --accent: __ACCENT__;
      --accent-soft: __ACCENT_SOFT__;
      --btn-bg: __BTN_BG__;
      --btn-hover: __BTN_HOVER__;
      --btn-text: __BTN_TEXT__;
      --ribbon-top: __RIBBON_TOP__;
      --ribbon-mid: __RIBBON_MID__;
      --ribbon-bot: __RIBBON_BOT__;
      --page-w: 346px;
      --page-h: 478px;
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    html, body {
      min-height: 100%;
      background-color: var(--page-bg);
      background-image:
        radial-gradient(circle at 20% 15%, rgba(255, 255, 255, 0.65), transparent 55%),
        linear-gradient(to right, rgba(28, 25, 23, 0.035) 1px, transparent 1px),
        linear-gradient(to bottom, rgba(28, 25, 23, 0.035) 1px, transparent 1px);
      background-size: 100% 100%, 44px 44px, 44px 44px;
      color: #24201B;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Hiragino Sans GB", sans-serif;
      -webkit-font-smoothing: antialiased;
      user-select: none;
      overflow-x: hidden;
    }

    .serif {
      font-family: "Noto Serif SC", "Songti SC", "STSong", "SimSun", Georgia, serif;
    }

    .mono {
      font-family: ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace;
    }

    .app {
      min-height: 100svh;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      padding: 24px 16px 28px;
    }

    /* Top bar */
    .topbar {
      width: 100%;
      max-width: 960px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 11px;
      letter-spacing: 0.16em;
      color: #8A8173;
      text-transform: uppercase;
    }

    .sound-btn {
      background: rgba(255, 255, 255, 0.65);
      border: 1px solid rgba(168, 155, 134, 0.45);
      color: #6B6254;
      border-radius: 999px;
      padding: 5px 12px;
      font-size: 11px;
      cursor: pointer;
      transition: all 0.2s ease;
    }
    .sound-btn:hover { border-color: #6B6254; color: #24201B; }

    /* Center stage */
    .stage-wrap {
      flex: 1;
      width: 100%;
      max-width: 960px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      padding: 20px 0 12px;
    }

    .hint {
      font-size: 13px;
      color: #7A7164;
      letter-spacing: 0.08em;
      margin-bottom: 24px;
      text-align: center;
      min-height: 20px;
      transition: opacity 0.25s ease;
    }

    .book-viewport {
      position: relative;
      display: flex;
      align-items: center;
      justify-content: center;
      perspective: 1800px;
      min-height: var(--page-h);
      width: 100%;
    }

    /* Book cloth & foil */
    .linen-cover {
      background-color: var(--cover-bg);
      background-image:
        var(--cover-grad),
        repeating-linear-gradient(0deg, rgba(255,255,255,0.024) 0px, rgba(255,255,255,0.024) 1px, transparent 1px, transparent 3px),
        repeating-linear-gradient(90deg, rgba(255,255,255,0.018) 0px, rgba(255,255,255,0.018) 1px, transparent 1px, transparent 3px);
    }

    .gold-foil {
      background: linear-gradient(135deg, #F5E3B3 0%, var(--accent) 42%, #AE8237 70%, #F0D99E 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      filter: drop-shadow(0 1px 1px rgba(0, 0, 0, 0.35));
    }

    .theme-linen .gold-foil {
      background: none;
      -webkit-text-fill-color: #4A3820;
      color: #4A3820;
      filter: none;
    }

    /* 3D Book Assembly */
    .book-assembly {
      position: relative;
      width: calc(var(--page-w) * 2);
      height: var(--page-h);
      transform-style: preserve-3d;
      transform: translateX(calc(var(--page-w) * -0.5));
      transition: transform 0.78s cubic-bezier(0.22, 1, 0.36, 1);
    }

    .book-assembly.is-open {
      transform: translateX(0);
    }

    /* Hardcover backing board around open spread */
    .hardcover-board {
      position: absolute;
      inset: -7px;
      border-radius: 10px;
      border: 1px solid var(--cover-border);
      box-shadow: 0 28px 56px -18px rgba(14, 20, 36, 0.42);
      opacity: 0;
      transition: opacity 0.65s ease;
      pointer-events: none;
    }
    .book-assembly.is-open .hardcover-board {
      opacity: 1;
    }

    /* Ribbon bookmark */
    .ribbon {
      position: absolute;
      left: 50%;
      bottom: -36px;
      transform: translateX(-50%);
      width: 15px;
      height: 40px;
      background: linear-gradient(to bottom, var(--ribbon-top), var(--ribbon-mid), var(--ribbon-bot));
      clip-path: polygon(0 0, 100% 0, 100% 100%, 50% 78%, 0 100%);
      box-shadow: 0 6px 12px rgba(0, 0, 0, 0.25);
      opacity: 0;
      transition: opacity 0.4s ease 0.35s;
      pointer-events: none;
    }
    .book-assembly.is-open .ribbon {
      opacity: 1;
    }

    /* Paper edges on right when closed */
    .closed-edges {
      position: absolute;
      top: 8px;
      bottom: 8px;
      left: calc(var(--page-w) * 2 - 2px);
      width: 13px;
      border-radius: 0 4px 4px 0;
      border: 1px solid #C9BC9E;
      border-left: none;
      background-color: #EFE7D5;
      background-image: repeating-linear-gradient(to right, rgba(60,44,24,0.14) 0px, rgba(60,44,24,0.14) 1px, transparent 1px, transparent 3px);
      transition: opacity 0.25s ease;
      pointer-events: none;
    }
    .book-assembly.is-open .closed-edges {
      opacity: 0;
    }

    /* Ivory inside pages */
    .page-slot {
      position: absolute;
      top: 0;
      width: var(--page-w);
      height: var(--page-h);
      overflow: hidden;
    }

    .page-left {
      left: 0;
      background-color: #F6F0E2;
      background-image:
        linear-gradient(to right, rgba(255,255,255,0.28) 0%, transparent 12%, transparent 86%, rgba(45, 32, 16, 0.14) 97%, rgba(30, 20, 10, 0.24) 100%),
        radial-gradient(ellipse at 45% 40%, rgba(255, 253, 248, 0.55) 0%, rgba(235, 225, 205, 0.35) 100%);
      border-right: 1px solid rgba(214, 201, 176, 0.78);
    }

    .page-slot.page-left {
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.06s ease 0s;
    }

    .book-assembly.is-open .page-slot.page-left {
      opacity: 1;
      pointer-events: auto;
      transition: opacity 0.12s ease 0.42s;
    }

    .page-right {
      left: var(--page-w);
      background-color: #F8F3E6;
      background-image:
        linear-gradient(to right, rgba(30, 20, 10, 0.22) 0%, rgba(45, 32, 16, 0.10) 4%, transparent 14%, transparent 92%, rgba(45, 32, 16, 0.06) 100%),
        radial-gradient(ellipse at 55% 42%, rgba(255, 254, 250, 0.6) 0%, rgba(238, 228, 208, 0.32) 100%);
      cursor: pointer;
    }

    .page-inner-frame {
      position: absolute;
      inset: 16px;
      border: 1px solid rgba(199, 179, 142, 0.48);
      pointer-events: none;
    }
    .page-inner-frame::after {
      content: "";
      position: absolute;
      inset: 3px;
      border: 1px solid rgba(199, 179, 142, 0.22);
    }

    .page-content {
      position: relative;
      z-index: 2;
      height: 100%;
      padding: 38px 36px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
    }

    .page-kicker {
      font-size: 9.5px;
      letter-spacing: 0.24em;
      color: rgba(154, 137, 107, 0.74);
      text-transform: uppercase;
    }

    .left-center {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      opacity: 0.55;
    }

    .left-page-label {
      font-size: 11px;
      letter-spacing: 0.28em;
      color: #8B7858;
    }

    .page-folio {
      font-size: 10.5px;
      letter-spacing: 0.18em;
      color: #8F7D60;
    }

    .answer-text {
      font-size: 21px;
      font-weight: 500;
      color: #241F18;
      line-height: 1.9;
      letter-spacing: 0.04em;
      max-width: 14.5em;
      text-shadow: 0 1px 0 rgba(255, 252, 244, 0.65);
    }

    .folio-rule {
      width: 32px;
      height: 1px;
      background: rgba(199, 179, 142, 0.65);
      margin-bottom: 8px;
    }

    /* Front Cover (Hinged at Spine) */
    .front-cover-leaf {
      position: absolute;
      top: 0;
      left: var(--page-w);
      width: var(--page-w);
      height: var(--page-h);
      transform-origin: left center;
      transform-style: preserve-3d;
      transform: rotateY(0deg);
      transition: transform 0.78s cubic-bezier(0.22, 1, 0.36, 1);
      z-index: 20;
      cursor: pointer;
    }

    .book-assembly.is-open .front-cover-leaf {
      transform: rotateY(-180deg);
      pointer-events: none;
    }

    .cover-face {
      position: absolute;
      inset: 0;
      backface-visibility: hidden;
      -webkit-backface-visibility: hidden;
    }

    .cover-front {
      border-radius: 4px 10px 10px 4px;
      border: 1px solid var(--cover-border);
      box-shadow: 0 24px 48px -14px rgba(14, 22, 40, 0.45);
      overflow: hidden;
    }

    .cover-back {
      transform: rotateY(180deg);
      overflow: hidden;
    }

    .cover-spine-shadow {
      position: absolute;
      inset: 0 auto 0 0;
      width: 28px;
      background: linear-gradient(to right, rgba(10, 15, 29, 0.75), rgba(36, 50, 84, 0.35), transparent);
      border-right: 1px solid rgba(212, 175, 106, 0.2);
      pointer-events: none;
    }

    .theme-linen .cover-spine-shadow {
      background: linear-gradient(to right, rgba(120, 100, 72, 0.28), rgba(160, 140, 110, 0.12), transparent);
      border-right-color: rgba(122, 93, 51, 0.22);
    }

    .cover-frame {
      position: absolute;
      top: 16px;
      bottom: 16px;
      right: 16px;
      left: 36px;
      border: 1px solid var(--accent-soft);
      pointer-events: none;
    }
    .cover-frame::after {
      content: "";
      position: absolute;
      inset: 4px;
      border: 1px solid var(--accent-soft);
      opacity: 0.45;
    }

    .cover-inner {
      position: relative;
      z-index: 2;
      height: 100%;
      padding: 44px 24px 40px 44px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      text-align: center;
    }

    .cover-owner {
      font-size: 13px;
      letter-spacing: 0.38em;
      padding-left: 0.38em;
      color: var(--accent);
      opacity: 0.9;
      margin-bottom: 6px;
    }

    .cover-title {
      font-size: 40px;
      font-weight: 600;
      letter-spacing: 0.22em;
      padding-left: 0.22em;
      line-height: 1.25;
    }

    .cover-rule {
      width: 42px;
      height: 1px;
      background: linear-gradient(to right, transparent, var(--accent), transparent);
      margin: 14px auto;
      opacity: 0.85;
    }

    .cover-sub {
      font-size: 12px;
      letter-spacing: 0.2em;
      color: var(--accent-soft);
    }

    .cover-cta {
      font-size: 10px;
      letter-spacing: 0.22em;
      color: var(--accent-soft);
    }

    /* Turning page leaf animation inside open spread — text printed directly on turning paper */
    .turning-leaf {
      position: absolute;
      top: 0;
      left: var(--page-w);
      width: var(--page-w);
      height: var(--page-h);
      transform-origin: left center;
      transform-style: preserve-3d;
      z-index: 15;
      pointer-events: none;
      opacity: 0;
      visibility: hidden;
      will-change: transform;
    }

    .turning-leaf.flip-next {
      opacity: 1;
      visibility: visible;
      animation: pageFlipNext 0.64s cubic-bezier(0.28, 0.08, 0.22, 1) forwards;
    }

    .turning-leaf.flip-prev {
      opacity: 1;
      visibility: visible;
      animation: pageFlipPrev 0.64s cubic-bezier(0.28, 0.08, 0.22, 1) forwards;
    }

    .turning-leaf .turn-shade {
      position: absolute;
      inset: 0;
      pointer-events: none;
      z-index: 5;
      opacity: 0;
    }

    .turning-leaf.flip-next .turn-shade-front,
    .turning-leaf.flip-prev .turn-shade-front {
      background: linear-gradient(to left, rgba(24, 16, 8, 0.20) 0%, rgba(24, 16, 8, 0.05) 35%, transparent 75%);
      animation: shadePulse 0.64s ease forwards;
    }

    .turning-leaf.flip-next .turn-shade-back,
    .turning-leaf.flip-prev .turn-shade-back {
      background: linear-gradient(to right, rgba(24, 16, 8, 0.20) 0%, rgba(24, 16, 8, 0.05) 35%, transparent 75%);
      animation: shadePulse 0.64s ease forwards;
    }

    @keyframes shadePulse {
      0% { opacity: 0; }
      45% { opacity: 0.9; }
      100% { opacity: 0; }
    }

    @keyframes pageFlipNext {
      0% { transform: rotateY(0deg); }
      100% { transform: rotateY(-180deg); }
    }

    @keyframes pageFlipPrev {
      0% { transform: rotateY(-180deg); }
      100% { transform: rotateY(0deg); }
    }

    /* Controls below book */
    .controls {
      margin-top: 44px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 12px;
    }

    .btn-row {
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 10px;
    }

    .btn {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 9px 15px;
      border-radius: 12px;
      font-size: 12.5px;
      border: 1px solid rgba(168, 155, 134, 0.55);
      background: rgba(255, 255, 255, 0.82);
      color: #443E35;
      cursor: pointer;
      transition: all 0.18s ease;
    }
    .btn:hover:not(:disabled) { border-color: #6B6254; color: #181512; }
    .btn:disabled { opacity: 0.35; cursor: not-allowed; }

    .btn-primary {
      background: var(--btn-bg);
      border-color: var(--btn-bg);
      color: var(--btn-text);
      padding: 10px 22px;
      font-weight: 600;
      letter-spacing: 0.04em;
      box-shadow: 0 10px 22px -10px rgba(14, 22, 40, 0.45);
    }
    .btn-primary:hover:not(:disabled) {
      background: var(--btn-hover);
      border-color: var(--btn-hover);
      color: var(--btn-text);
    }

    .btn-ghost {
      background: transparent;
      border-color: transparent;
      color: #7A7164;
      padding: 9px 11px;
    }
    .btn-ghost:hover:not(:disabled) {
      background: rgba(0, 0, 0, 0.045);
      color: #24201B;
    }

    .hidden { display: none !important; }

    .source-wrap {
      min-height: 28px;
      display: flex;
      align-items: center;
      justify-content: center;
    }

    .source-pill {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 4px 13px;
      border-radius: 999px;
      background: #F6F0E2;
      border: 1px solid #D4C5A9;
      font-size: 11px;
      color: #7C694A;
      opacity: 0;
      transform: translateY(-4px);
      transition: all 0.2s ease;
      pointer-events: none;
    }

    .source-pill.visible {
      opacity: 1;
      transform: translateY(0);
      pointer-events: auto;
    }

    .footer-tip {
      font-size: 11px;
      color: #9A9080;
      letter-spacing: 0.04em;
      text-align: center;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: center;
      gap: 8px 14px;
    }
    .footer-link {
      color: #6B6254;
      text-decoration: underline;
      text-underline-offset: 4px;
      text-decoration-color: rgba(154, 144, 128, 0.5);
      transition: color 0.18s ease, text-decoration-color 0.18s ease;
    }
    .footer-link:hover {
      color: #162038;
      text-decoration-color: #162038;
    }

    /* Share preview modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      z-index: 90;
      background: rgba(15, 18, 28, 0.58);
      backdrop-filter: blur(6px);
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 16px;
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease;
    }
    .modal-backdrop.open {
      opacity: 1;
      pointer-events: auto;
    }
    .modal-card {
      width: 100%;
      max-width: 396px;
      background: #FCFBF7;
      border: 1px solid rgba(199, 179, 142, 0.65);
      border-radius: 18px;
      box-shadow: 0 28px 60px -16px rgba(10, 14, 24, 0.5);
      padding: 20px;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 14px;
      transform: translateY(10px) scale(0.97);
      transition: transform 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }
    .modal-backdrop.open .modal-card {
      transform: translateY(0) scale(1);
    }
    .modal-header {
      width: 100%;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 12px;
      color: #7A7164;
    }
    .modal-close {
      background: transparent;
      border: none;
      color: #7A7164;
      font-size: 18px;
      line-height: 1;
      cursor: pointer;
      padding: 4px 7px;
      border-radius: 8px;
    }
    .modal-close:hover { background: rgba(0,0,0,0.06); color: #24201B; }
    .modal-preview-img {
      width: 100%;
      max-width: 296px;
      border-radius: 10px;
      box-shadow: 0 18px 36px -12px rgba(14, 22, 40, 0.42);
      border: 1px solid rgba(199, 179, 142, 0.5);
      display: block;
    }
    .modal-toggle {
      padding: 5px 12px;
      border-radius: 999px;
      font-size: 11px;
      border: 1px solid rgba(168, 155, 134, 0.55);
      background: transparent;
      color: #6B6254;
      cursor: pointer;
      transition: all 0.18s ease;
    }
    .modal-toggle.active {
      background: rgba(22, 32, 56, 0.08);
      border-color: rgba(22, 32, 56, 0.35);
      color: #162038;
    }
    .modal-actions {
      width: 100%;
      display: flex;
      gap: 10px;
    }
    .modal-actions .btn-primary { flex: 1; justify-content: center; }

    /* Mobile responsive single-page mode */
    @media (max-width: 760px) {
      :root {
        --page-w: min(320px, calc(100vw - 40px));
        --page-h: 440px;
      }
      .book-assembly {
        width: var(--page-w);
        transform: translateX(0);
      }
      .book-assembly.is-open {
        transform: translateX(0);
      }
      .page-left, .ribbon { display: none; }
      .page-right, .front-cover-leaf, .turning-leaf { left: 0; }
      .closed-edges { left: calc(var(--page-w) - 2px); }
      .book-assembly.is-open .front-cover-leaf {
        transform: rotateY(-115deg);
        opacity: 0;
        transition: transform 0.65s cubic-bezier(0.22, 1, 0.36, 1), opacity 0.45s ease 0.2s;
      }
      .answer-text { font-size: 19px; }
      .cover-title { font-size: 34px; }
    }

    /* ================= 立式书脊藏书架（其他人的答案之书） ================= */
    .shelf-section {
      width: 100%;
      max-width: 780px;
      margin: 26px auto 12px;
      padding-top: 22px;
      border-top: 1px solid rgba(138, 118, 86, 0.18);
      display: flex;
      flex-direction: column;
      align-items: center;
    }
    .shelf-section.hidden { display: none; }
    .shelf-header {
      width: 100%;
      max-width: 540px;
      display: flex;
      flex-wrap: wrap;
      align-items: baseline;
      justify-content: space-between;
      gap: 6px 14px;
      margin-bottom: 12px;
      padding: 0 4px;
    }
    .shelf-title {
      font-size: 15px;
      font-weight: 600;
      color: #2B251E;
      letter-spacing: 0.08em;
    }
    .shelf-meta {
      font-size: 11px;
      color: #7D7262;
    }
    .shelf-spines {
      display: flex;
      align-items: flex-end;
      justify-content: center;
      gap: 6px;
      padding: 18px 10px 2px;
      position: relative;
      z-index: 2;
    }
    .shelf-bookend {
      width: 10px;
      height: 104px;
      border-radius: 3px 0 0 0;
      background: linear-gradient(90deg, #5C4630 0%, #7C6042 45%, #4A3724 100%);
      box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
    }
    .shelf-bookend.right {
      border-radius: 0 3px 0 0;
      background: linear-gradient(90deg, #4A3724 0%, #7C6042 55%, #5C4630 100%);
    }
    .spine-btn {
      appearance: none;
      border: 0;
      background: transparent;
      padding: 0;
      cursor: pointer;
      display: flex;
      flex-direction: column;
      align-items: center;
      transition: transform 0.22s cubic-bezier(0.22, 1, 0.36, 1);
      position: relative;
    }
    .spine-btn:hover { transform: translateY(-16px); }
    .spine-btn.active { transform: translateY(-11px); }
    .spine-btn.active:hover { transform: translateY(-18px); }
    .spine-pages-top {
      width: 88%;
      height: 4px;
      border-radius: 2px 2px 0 0;
      margin-bottom: -1px;
      background: linear-gradient(180deg, #ECE3CF 0%, #D4C7AE 100%);
    }
    .spine-body {
      width: 100%;
      flex: 1;
      border-radius: 3px 3px 2px 2px;
      border: 1px solid rgba(255, 255, 255, 0.12);
      padding: 11px 3px;
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: space-between;
      box-shadow: 2px 8px 16px -6px rgba(14, 22, 40, 0.45);
      transition: box-shadow 0.22s ease;
    }
    .spine-btn.active .spine-body {
      box-shadow: 0 0 0 1.5px #D4AF6A, 0 14px 24px -6px rgba(14, 22, 40, 0.55);
    }
    .spine-bands {
      width: 74%;
      display: flex;
      flex-direction: column;
      gap: 3px;
    }
    .spine-band-thick { height: 1.5px; opacity: 0.72; }
    .spine-band-thin { height: 1px; opacity: 0.35; }
    .spine-name {
      writing-mode: vertical-rl;
      text-orientation: upright;
      font-weight: 600;
      letter-spacing: 0.2em;
      line-height: 1;
      padding: 6px 0;
    }
    .spine-count {
      font-size: 8.5px;
      opacity: 0.8;
    }
    .shelf-plank-wrap {
      width: 100%;
      max-width: 540px;
    }
    .shelf-plank-top {
      height: 10px;
      border-radius: 4px 4px 0 0;
      background: linear-gradient(180deg, #C7A479 0%, #A98256 60%, #926D44 100%);
      box-shadow: inset 0 2px 5px rgba(255, 244, 225, 0.28);
    }
    .shelf-plank-front {
      height: 13px;
      border-radius: 0 0 4px 4px;
      background: linear-gradient(180deg, #7C5A37 0%, #5E4226 70%, #4A331C 100%);
      box-shadow: 0 14px 26px -6px rgba(28, 20, 12, 0.35);
    }
    @media (max-width: 600px) {
      .shelf-bookend { display: none; }
      .shelf-spines { gap: 4px; }
    }
  </style>
</head>
<body class="theme-__THEME_KEY__">
  <div class="app">
    <header class="topbar mono">
      <span>THE BOOK OF ANSWERS</span>
      <button id="soundToggle" class="sound-btn mono" type="button">音效：开</button>
    </header>

    <main class="stage-wrap">
      <p id="hintText" class="hint">闭上眼睛默念你的问题，按住封面或下方按钮，在直觉停下时松手</p>

      <div class="book-viewport">
        <div id="bookAssembly" class="book-assembly">
          <div class="hardcover-board linen-cover" aria-hidden="true"></div>
          <div class="ribbon" aria-hidden="true"></div>
          <div class="closed-edges" aria-hidden="true"></div>

          <!-- Left ivory page -->
          <div class="page-slot page-left">
            <div class="page-inner-frame"></div>
            <div class="page-content">
              <span class="page-kicker mono">THE BOOK OF ANSWERS</span>
              <div class="left-center">
                <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:#9E8454;">
                  <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                  <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.16"/>
                  <circle cx="24" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                  <circle cx="40" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                  <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                </svg>
                <span id="leftPageLabel" class="left-page-label serif">第 1 页</span>
              </div>
              <span id="leftPageFolio" class="page-folio mono">— 001 —</span>
            </div>
          </div>

          <!-- Right ivory answer page -->
          <div id="rightPageSlot" class="page-slot page-right" title="点击翻到下一页">
            <div class="page-inner-frame"></div>
            <div class="page-content">
              <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:#A88C57;opacity:0.75;">
                <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.16"/>
                <circle cx="24" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                <circle cx="40" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
              </svg>
              <p id="answerText" class="answer-text serif"></p>
              <div style="display:flex;flex-direction:column;align-items:center;">
                <div class="folio-rule"></div>
                <span id="rightPageFolio" class="page-folio mono">p. 001</span>
              </div>
            </div>
          </div>

          <!-- Turning paper leaf overlay (carries real printed text on both front & back faces!) -->
          <div id="turningLeaf" class="turning-leaf" aria-hidden="true">
            <div class="cover-face page-right" style="left:0;width:100%;height:100%;">
              <div class="turn-shade turn-shade-front"></div>
              <div class="page-inner-frame"></div>
              <div class="page-content">
                <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:#A88C57;opacity:0.75;">
                  <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                  <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.16"/>
                  <circle cx="24" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                  <circle cx="40" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                  <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                </svg>
                <p id="turnFrontText" class="answer-text serif"></p>
                <div style="display:flex;flex-direction:column;align-items:center;">
                  <div class="folio-rule"></div>
                  <span id="turnFrontFolio" class="page-folio mono">p. 001</span>
                </div>
              </div>
            </div>
            <div class="cover-face cover-back page-left" style="left:0;width:100%;height:100%;">
              <div class="turn-shade turn-shade-back"></div>
              <div class="page-inner-frame"></div>
              <div class="page-content">
                <span class="page-kicker mono">THE BOOK OF ANSWERS</span>
                <div class="left-center">
                  <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:#9E8454;">
                    <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                    <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.16"/>
                    <circle cx="24" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                    <circle cx="40" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                    <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                  </svg>
                  <span id="turnBackLabel" class="left-page-label serif">第 1 页</span>
                </div>
                <span id="turnBackFolio" class="page-folio mono">— 001 —</span>
              </div>
            </div>
          </div>

          <!-- Hinged Hardcover Front -->
          <div id="frontCoverLeaf" class="front-cover-leaf" role="button" tabindex="0" aria-label="翻开答案之书">
            <div class="cover-face cover-front linen-cover">
              <div class="cover-spine-shadow"></div>
              <div class="cover-frame"></div>
              <div class="cover-inner">
                <div style="display:flex;flex-direction:column;align-items:center;gap:8px;">
                  <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:var(--accent);">
                    <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                    <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.18"/>
                    <circle cx="24" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                    <circle cx="40" cy="10" r="1.2" fill="currentColor" fill-opacity="0.65"/>
                    <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                  </svg>
                  <span class="mono" style="font-size:9.5px;letter-spacing:0.28em;color:var(--accent-soft);">THE BOOK OF ANSWERS</span>
                </div>

                <div>
                  <div class="cover-rule"></div>
                  <p id="coverOwner" class="cover-owner serif">__OWNER_TEXT__</p>
                  <h1 class="cover-title gold-foil serif">答案之书</h1>
                  <div class="cover-rule"></div>
                  <p id="coverSub" class="cover-sub serif">默念所惑 · 随缘翻开</p>
                </div>

                <span id="coverCta" class="cover-cta mono">按住或点击翻开</span>
              </div>
            </div>

            <div class="cover-face cover-back page-left">
              <div class="page-inner-frame"></div>
              <div class="page-content">
                <span class="page-kicker mono">THE BOOK OF ANSWERS</span>
                <div class="left-center">
                  <svg width="64" height="20" viewBox="0 0 64 20" fill="none" aria-hidden="true" style="color:#9E8454;">
                    <line x1="0" y1="10" x2="22" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                    <path d="M32 3L36 10L32 17L28 10L32 3Z" stroke="currentColor" stroke-width="0.95" fill="currentColor" fill-opacity="0.16"/>
                    <line x1="42" y1="10" x2="64" y2="10" stroke="currentColor" stroke-width="0.8" stroke-opacity="0.55"/>
                  </svg>
                  <span id="backCoverPageLabel" class="left-page-label serif">第 1 页</span>
                </div>
                <span id="backCoverFolio" class="page-folio mono">— 001 —</span>
              </div>
            </div>
          </div>
        </div>
      </div>

      <div class="controls">
        <div class="btn-row mono">
          <button id="prevBtn" class="btn hidden" type="button" title="上一页 (←)">←</button>
          <button id="mainActionBtn" class="btn btn-primary" type="button">✦ 默念并翻开答案</button>
          <button id="nextBtn" class="btn hidden" type="button" title="下一页 (→)">→</button>
          <button id="closeBtn" class="btn hidden" type="button">合上</button>
          <button id="shareBtn" class="btn btn-ghost hidden" type="button" title="把当前这一页保存为高清书页图发给朋友">分享这页</button>
          <button id="copyBtn" class="btn btn-ghost hidden" type="button">复制</button>
          <button id="sourceBtn" class="btn btn-ghost hidden" type="button">出处</button>
        </div>

        <div class="source-wrap">
          <div id="sourcePill" class="source-pill mono"></div>
        </div>
      </div>
      <section id="shelfSection" class="shelf-section hidden" aria-label="其他人的答案之书">
        <div class="shelf-header">
          <span class="shelf-title serif">其他人的答案之书</span>
          <span id="shelfMeta" class="shelf-meta"></span>
        </div>
        <div id="shelfSpines" class="shelf-spines"></div>
        <div class="shelf-plank-wrap">
          <div class="shelf-plank-top"></div>
          <div class="shelf-plank-front"></div>
        </div>
      </section>
    </main>

    <footer class="footer-tip mono">
      <span id="footerCount">共收录 __TOTAL_PAGES__ 页真实原话 · 桌面端可按住 Space 寻觅答案</span>
      <a class="footer-link" href="https://github.com/Acksning/my-book-of-answers" target="_blank" rel="noopener noreferrer">制作属于你自己的答案之书 ↗</a>
    </footer>
  </div>

  <!-- 分享书页卡片预览弹窗 -->
  <div id="shareModal" class="modal-backdrop" role="dialog" aria-modal="true" aria-label="书页分享预览">
    <div class="modal-card">
      <div class="modal-header mono">
        <span id="modalTitle">书页分享预览</span>
        <button id="modalCloseBtn" class="modal-close" type="button" aria-label="关闭">×</button>
      </div>
      <img id="modalPreviewImg" class="modal-preview-img" alt="书页分享卡片预览" />
      <button id="modalSourceToggle" class="modal-toggle mono" type="button">卡片附带真实出处</button>
      <div class="modal-actions mono">
        <button id="modalCopyImgBtn" class="btn btn-primary" type="button" title="复制高清图片后可直接粘贴给朋友">复制图片</button>
        <button id="modalDownloadBtn" class="btn" type="button">下载图片</button>
        <button id="modalCopyBtn" class="btn btn-ghost" type="button">文字</button>
      </div>
    </div>
  </div>

  <script>
    const THEMES_MAP = __THEMES_JSON__;
    const BOOKS = __BOOKS_JSON__;
    let activeBookIdx = 0;
    let BOOK_TITLE = BOOKS[0].title;
    let ENTRIES = BOOKS[0].entries;

    let isOpen = false;
    let currentIdx = 0;
    let showSource = false;
    let soundEnabled = true;
    let isHolding = false;
    let flutterTimer = null;
    let flipCleanupTimer = null;
    let audioCtx = null;
    const recentIndices = [];

    const els = {
      book: document.getElementById('bookAssembly'),
      frontCover: document.getElementById('frontCoverLeaf'),
      rightSlot: document.getElementById('rightPageSlot'),
      turningLeaf: document.getElementById('turningLeaf'),
      hint: document.getElementById('hintText'),
      coverCta: document.getElementById('coverCta'),
      leftLabel: document.getElementById('leftPageLabel'),
      leftFolio: document.getElementById('leftPageFolio'),
      backLabel: document.getElementById('backCoverPageLabel'),
      backFolio: document.getElementById('backCoverFolio'),
      answerText: document.getElementById('answerText'),
      rightFolio: document.getElementById('rightPageFolio'),
      turnFrontText: document.getElementById('turnFrontText'),
      turnFrontFolio: document.getElementById('turnFrontFolio'),
      turnBackLabel: document.getElementById('turnBackLabel'),
      turnBackFolio: document.getElementById('turnBackFolio'),
      prevBtn: document.getElementById('prevBtn'),
      nextBtn: document.getElementById('nextBtn'),
      mainBtn: document.getElementById('mainActionBtn'),
      closeBtn: document.getElementById('closeBtn'),
      shareBtn: document.getElementById('shareBtn'),
      copyBtn: document.getElementById('copyBtn'),
      sourceBtn: document.getElementById('sourceBtn'),
      sourcePill: document.getElementById('sourcePill'),
      soundToggle: document.getElementById('soundToggle'),
      shareModal: document.getElementById('shareModal'),
      modalTitle: document.getElementById('modalTitle'),
      modalCloseBtn: document.getElementById('modalCloseBtn'),
      modalPreviewImg: document.getElementById('modalPreviewImg'),
      modalSourceToggle: document.getElementById('modalSourceToggle'),
      modalCopyImgBtn: document.getElementById('modalCopyImgBtn'),
      modalDownloadBtn: document.getElementById('modalDownloadBtn'),
      modalCopyBtn: document.getElementById('modalCopyBtn'),
    };

    function pad(n) { return String(n).padStart(3, '0'); }

    function ensureAudio() {
      if (!soundEnabled) return null;
      if (!audioCtx) {
        const Ctx = window.AudioContext || window.webkitAudioContext;
        if (Ctx) audioCtx = new Ctx();
      }
      if (audioCtx && audioCtx.state === 'suspended') {
        audioCtx.resume().catch(() => {});
      }
      return audioCtx;
    }

    function playPaperSound(type) {
      const ctx = ensureAudio();
      if (!ctx) return;
      const now = ctx.currentTime;
      const duration = type === 'flutter' ? 0.036 : 0.14;
      const len = Math.max(1, Math.floor(ctx.sampleRate * duration));
      const buf = ctx.createBuffer(1, len, ctx.sampleRate);
      const data = buf.getChannelData(0);
      for (let i = 0; i < len; i++) {
        const t = i / len;
        data[i] = (Math.random() * 2 - 1) * Math.pow(Math.sin(t * Math.PI), 0.8);
      }
      const src = ctx.createBufferSource();
      src.buffer = buf;
      const filter = ctx.createBiquadFilter();
      filter.type = 'bandpass';
      filter.frequency.setValueAtTime(type === 'flutter' ? 1850 + Math.random() * 500 : 1100, now);
      filter.Q.value = 1.2;
      const gain = ctx.createGain();
      gain.gain.setValueAtTime(type === 'flutter' ? 0.09 : 0.15, now);
      gain.gain.exponentialRampToValueAtTime(0.001, now + duration);
      src.connect(filter);
      filter.connect(gain);
      gain.connect(ctx.destination);
      src.start(now);
      src.stop(now + duration + 0.01);
    }

    function pickRandomIdx() {
      const pool = [];
      for (let i = 0; i < ENTRIES.length; i++) {
        if (!recentIndices.includes(i)) pool.push(i);
      }
      const list = pool.length ? pool : ENTRIES.map((_, i) => i);
      const picked = list[Math.floor(Math.random() * list.length)];
      recentIndices.push(picked);
      if (recentIndices.length > 6) recentIndices.shift();
      return picked;
    }

    function setLeftSlot(item, fallbackIdx) {
      const pNum = item.page || (fallbackIdx + 1);
      const folio = pad(pNum);
      els.leftLabel.textContent = `第 ${pNum} 页`;
      els.leftFolio.textContent = `— ${folio} —`;
      els.backLabel.textContent = `第 ${pNum} 页`;
      els.backFolio.textContent = `— ${folio} —`;
    }

    function setRightSlot(item, fallbackIdx) {
      const pNum = item.page || (fallbackIdx + 1);
      const folio = pad(pNum);
      els.answerText.textContent = item.text;
      els.rightFolio.textContent = `p. ${folio}`;
      els.sourcePill.textContent = item.source ? `第 ${folio} 页出处 · ${item.source}` : `第 ${folio} 页`;
      els.sourceBtn.classList.toggle('hidden', !isOpen || !item.source);
    }

    function renderPage(idx, animateDir = null) {
      const prevIdx = currentIdx;
      const prevItem = ENTRIES[prevIdx];
      const nextItem = ENTRIES[idx];
      currentIdx = idx;

      showSource = false;
      els.sourcePill.classList.remove('visible');
      els.copyBtn.textContent = '复制';

      if (animateDir && prevItem && prevIdx !== idx) {
        if (flipCleanupTimer) clearTimeout(flipCleanupTimer);
        els.turningLeaf.classList.remove('flip-next', 'flip-prev');

        if (animateDir === 'next') {
          // 向前翻：翻转页正面印旧答案、背面印新左页；底层右页提前换成新答案，翻转页掀开自然露出，零闪烁！
          const prevP = prevItem.page || (prevIdx + 1);
          const nextP = nextItem.page || (idx + 1);
          els.turnFrontText.textContent = prevItem.text;
          els.turnFrontFolio.textContent = `p. ${pad(prevP)}`;
          els.turnBackLabel.textContent = `第 ${nextP} 页`;
          els.turnBackFolio.textContent = `— ${pad(nextP)} —`;

          setLeftSlot(prevItem, prevIdx);
          setRightSlot(nextItem, idx);
        } else {
          // 向回翻：翻转页背面印旧左页、正面印新答案；底层左页提前换成新左页，翻转页掀开自然落到右边，零闪烁！
          const prevP = prevItem.page || (prevIdx + 1);
          const nextP = nextItem.page || (idx + 1);
          els.turnBackLabel.textContent = `第 ${prevP} 页`;
          els.turnBackFolio.textContent = `— ${pad(prevP)} —`;
          els.turnFrontText.textContent = nextItem.text;
          els.turnFrontFolio.textContent = `p. ${pad(nextP)}`;

          setLeftSlot(nextItem, idx);
          setRightSlot(prevItem, prevIdx);
        }

        void els.turningLeaf.offsetWidth;
        els.turningLeaf.classList.add(animateDir === 'prev' ? 'flip-prev' : 'flip-next');

        flipCleanupTimer = setTimeout(() => {
          setLeftSlot(nextItem, idx);
          setRightSlot(nextItem, idx);
          els.turningLeaf.classList.remove('flip-next', 'flip-prev');
        }, 650);
      } else {
        setLeftSlot(nextItem, idx);
        setRightSlot(nextItem, idx);
      }

      els.prevBtn.disabled = currentIdx === 0;
      els.nextBtn.disabled = currentIdx >= ENTRIES.length - 1;
    }

    function syncOpenUI() {
      els.book.classList.toggle('is-open', isOpen);
      els.prevBtn.classList.toggle('hidden', !isOpen);
      els.nextBtn.classList.toggle('hidden', !isOpen);
      els.closeBtn.classList.toggle('hidden', !isOpen);
      els.shareBtn.classList.toggle('hidden', !isOpen);
      els.copyBtn.classList.toggle('hidden', !isOpen);
      const hasSource = Boolean(ENTRIES[currentIdx] && ENTRIES[currentIdx].source);
      els.sourceBtn.classList.toggle('hidden', !isOpen || !hasSource);
      els.mainBtn.textContent = isOpen ? '✦ 再寻一页答案' : '✦ 默念并翻开答案';
      els.hint.textContent = isOpen
        ? '这一页，留给你刚才心里的那个问题'
        : '闭上眼睛默念你的问题，按住封面或下方按钮，在直觉停下时松手';
    }

    function revealRandom() {
      const next = pickRandomIdx();
      playPaperSound('turn');
      if (!isOpen) {
        isOpen = true;
        renderPage(next, null);
        syncOpenUI();
      } else {
        renderPage(next, next < currentIdx ? 'prev' : 'next');
      }
    }

    function startHold() {
      if (isHolding) return;
      isHolding = true;
      els.mainBtn.textContent = '✦ 松手停在这一页';
      els.coverCta.textContent = '松手即可停下';
      els.hint.textContent = '书页翻动中……松手即可停在你的那一页';
      playPaperSound('flutter');
      flutterTimer = setInterval(() => playPaperSound('flutter'), 85);
    }

    function endHold() {
      if (!isHolding) return;
      isHolding = false;
      if (flutterTimer) {
        clearInterval(flutterTimer);
        flutterTimer = null;
      }
      els.coverCta.textContent = '按住或点击翻开';
      revealRandom();
    }

    function closeBook() {
      if (!isOpen) return;
      isOpen = false;
      showSource = false;
      els.sourcePill.classList.remove('visible');
      playPaperSound('turn');
      syncOpenUI();
    }

    // Bind pointer events for hold-or-click
    [els.frontCover, els.mainBtn].forEach((el) => {
      el.addEventListener('pointerdown', (e) => {
        e.preventDefault();
        startHold();
      });
      el.addEventListener('pointerup', endHold);
      el.addEventListener('pointerleave', () => { if (isHolding) endHold(); });
      el.addEventListener('pointercancel', endHold);
    });

    els.prevBtn.addEventListener('click', () => {
      if (currentIdx > 0) {
        playPaperSound('turn');
        renderPage(currentIdx - 1, 'prev');
      }
    });

    els.nextBtn.addEventListener('click', () => {
      if (currentIdx < ENTRIES.length - 1) {
        playPaperSound('turn');
        renderPage(currentIdx + 1, 'next');
      }
    });

    els.rightSlot.addEventListener('click', () => {
      if (isOpen && currentIdx < ENTRIES.length - 1) {
        playPaperSound('turn');
        renderPage(currentIdx + 1, 'next');
      }
    });

    els.closeBtn.addEventListener('click', closeBook);

    els.sourceBtn.addEventListener('click', () => {
      showSource = !showSource;
      els.sourcePill.classList.toggle('visible', showSource);
    });

    let shareIncludeSource = false;
    let shareDataUrl = '';
    let isShareModalOpen = false;

    function buildShareCardDataUrl(item, includeSource) {
      const pNum = item.page || (currentIdx + 1);
      const folio = pad(pNum);
      const W = 900, H = 1200;
      const canvas = document.createElement('canvas');
      canvas.width = W;
      canvas.height = H;
      const ctx = canvas.getContext('2d');
      if (!ctx) return '';

      const styles = getComputedStyle(document.documentElement);
      const coverBg = styles.getPropertyValue('--cover-bg').trim() || '#151E34';

      ctx.fillStyle = coverBg;
      ctx.fillRect(0, 0, W, H);

      const m = 28, pw = W - m * 2, ph = H - m * 2;
      const grad = ctx.createRadialGradient(W * 0.5, H * 0.44, 60, W * 0.5, H * 0.5, H * 0.65);
      grad.addColorStop(0, '#FCF9F1');
      grad.addColorStop(1, '#F2EAD9');
      ctx.fillStyle = grad;
      ctx.fillRect(m, m, pw, ph);

      const spine = ctx.createLinearGradient(m, 0, m + 46, 0);
      spine.addColorStop(0, 'rgba(30, 20, 10, 0.16)');
      spine.addColorStop(1, 'rgba(30, 20, 10, 0)');
      ctx.fillStyle = spine;
      ctx.fillRect(m, m, 46, ph);

      ctx.strokeStyle = 'rgba(184, 155, 102, 0.62)';
      ctx.lineWidth = 2;
      ctx.strokeRect(m + 34, m + 34, pw - 68, ph - 68);
      ctx.strokeStyle = 'rgba(184, 155, 102, 0.28)';
      ctx.lineWidth = 1;
      ctx.strokeRect(m + 42, m + 42, pw - 84, ph - 84);

      ctx.fillStyle = 'rgba(148, 126, 86, 0.78)';
      ctx.font = '500 18px ui-monospace, SFMono-Regular, Menlo, monospace';
      ctx.textAlign = 'center';
      ctx.fillText('THE BOOK OF ANSWERS', W / 2, m + 106);

      ctx.strokeStyle = 'rgba(168, 140, 87, 0.65)';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(W / 2 - 90, m + 144); ctx.lineTo(W / 2 - 18, m + 144);
      ctx.moveTo(W / 2 + 18, m + 144); ctx.lineTo(W / 2 + 90, m + 144);
      ctx.stroke();
      ctx.beginPath();
      ctx.moveTo(W / 2, m + 132); ctx.lineTo(W / 2 + 10, m + 144);
      ctx.lineTo(W / 2, m + 156); ctx.lineTo(W / 2 - 10, m + 144);
      ctx.closePath();
      ctx.fillStyle = 'rgba(168, 140, 87, 0.18)';
      ctx.fill();
      ctx.stroke();

      const quote = item.text;
      const fontSize = quote.length > 28 ? 40 : quote.length > 18 ? 46 : 52;
      ctx.font = `500 ${fontSize}px "Noto Serif SC", "Songti SC", "STSong", Georgia, serif`;
      ctx.fillStyle = '#221D16';
      ctx.textAlign = 'center';
      ctx.textBaseline = 'middle';

      const maxLineW = pw - 190;
      const lines = [];
      let cur = '';
      for (const ch of quote) {
        if (ctx.measureText(cur + ch).width > maxLineW && cur) {
          lines.push(cur);
          cur = ch;
        } else {
          cur += ch;
        }
      }
      if (cur) lines.push(cur);

      const lh = fontSize * 1.82;
      const startY = H / 2 - ((lines.length - 1) * lh) / 2;
      lines.forEach((line, i) => ctx.fillText(line, W / 2, startY + i * lh));

      ctx.strokeStyle = 'rgba(184, 155, 102, 0.55)';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(W / 2 - 36, H - m - 156); ctx.lineTo(W / 2 + 36, H - m - 156);
      ctx.stroke();

      ctx.fillStyle = '#8F7D60';
      ctx.font = '500 20px ui-monospace, SFMono-Regular, Menlo, monospace';
      const metaLine = includeSource && item.source ? `p. ${folio}  ·  ${item.source}` : `p. ${folio}`;
      ctx.fillText(metaLine, W / 2, H - m - 118);

      ctx.fillStyle = 'rgba(143, 125, 96, 0.72)';
      ctx.font = '400 18px "Noto Serif SC", "Songti SC", serif';
      ctx.fillText(BOOK_TITLE, W / 2, H - m - 78);

      return canvas.toDataURL('image/png');
    }

    function openShareModal() {
      const item = ENTRIES[currentIdx];
      if (!item) return;
      const pNum = item.page || (currentIdx + 1);
      shareIncludeSource = showSource;
      shareDataUrl = buildShareCardDataUrl(item, shareIncludeSource);
      els.modalTitle.textContent = `书页分享预览 · p.${pad(pNum)}`;
      els.modalPreviewImg.src = shareDataUrl;
      els.modalCopyImgBtn.textContent = '复制图片';
      els.modalDownloadBtn.textContent = '下载图片';
      els.modalCopyBtn.textContent = '文字';
      if (item.source) {
        els.modalSourceToggle.classList.remove('hidden');
        els.modalSourceToggle.classList.toggle('active', shareIncludeSource);
        els.modalSourceToggle.textContent = shareIncludeSource ? `已附带出处：${item.source}` : '卡片附带真实出处';
      } else {
        els.modalSourceToggle.classList.add('hidden');
      }
      isShareModalOpen = true;
      els.shareModal.classList.add('open');
    }

    function closeShareModal() {
      isShareModalOpen = false;
      els.shareModal.classList.remove('open');
    }

    els.shareBtn.addEventListener('click', openShareModal);
    els.modalCloseBtn.addEventListener('click', closeShareModal);
    els.shareModal.addEventListener('click', (e) => {
      if (e.target === els.shareModal) closeShareModal();
    });

    els.modalSourceToggle.addEventListener('click', () => {
      const item = ENTRIES[currentIdx];
      if (!item) return;
      shareIncludeSource = !shareIncludeSource;
      shareDataUrl = buildShareCardDataUrl(item, shareIncludeSource);
      els.modalPreviewImg.src = shareDataUrl;
      els.modalSourceToggle.classList.toggle('active', shareIncludeSource);
      els.modalSourceToggle.textContent = shareIncludeSource ? `已附带出处：${item.source}` : '卡片附带真实出处';
    });

    els.modalCopyImgBtn.addEventListener('click', async () => {
      if (!shareDataUrl) return;
      try {
        if (!navigator.clipboard || typeof window.ClipboardItem === 'undefined') {
          throw new Error('unsupported');
        }
        const res = await fetch(shareDataUrl);
        const blob = await res.blob();
        await navigator.clipboard.write([new window.ClipboardItem({ 'image/png': blob })]);
        els.modalCopyImgBtn.textContent = '已复制图片';
        setTimeout(() => { els.modalCopyImgBtn.textContent = '复制图片'; }, 1800);
      } catch {
        els.modalCopyImgBtn.textContent = '请点下载保存';
        setTimeout(() => { els.modalCopyImgBtn.textContent = '复制图片'; }, 2200);
      }
    });

    els.modalDownloadBtn.addEventListener('click', () => {
      const item = ENTRIES[currentIdx];
      if (!item || !shareDataUrl) return;
      const pNum = item.page || (currentIdx + 1);
      const link = document.createElement('a');
      link.download = `${BOOK_TITLE}-p${pad(pNum)}.png`;
      link.href = shareDataUrl;
      link.click();
      els.modalDownloadBtn.textContent = '已保存';
      setTimeout(() => { els.modalDownloadBtn.textContent = '下载图片'; }, 1800);
    });

    els.modalCopyBtn.addEventListener('click', () => {
      const item = ENTRIES[currentIdx];
      if (!item) return;
      const pNum = item.page || (currentIdx + 1);
      const text = `「${item.text}」\n——《${BOOK_TITLE}》p.${pad(pNum)}`;
      navigator.clipboard?.writeText(text).catch(() => {});
      els.modalCopyBtn.textContent = '已复制';
      setTimeout(() => { els.modalCopyBtn.textContent = '文字'; }, 1600);
    });

    els.copyBtn.addEventListener('click', () => {
      const item = ENTRIES[currentIdx];
      const pNum = item.page || (currentIdx + 1);
      const text = `「${item.text}」\n——《${BOOK_TITLE}》p.${pad(pNum)}`;
      navigator.clipboard?.writeText(text).catch(() => {});
      els.copyBtn.textContent = '已复制';
      setTimeout(() => { els.copyBtn.textContent = '复制'; }, 1600);
    });

    els.soundToggle.addEventListener('click', () => {
      soundEnabled = !soundEnabled;
      els.soundToggle.textContent = soundEnabled ? '音效：开' : '音效：关';
    });

    window.addEventListener('keydown', (e) => {
      if (e.repeat) return;
      if (e.key === 'Escape' && isShareModalOpen) {
        closeShareModal();
        return;
      }
      if (isShareModalOpen) return;
      if (e.code === 'Space') {
        e.preventDefault();
        startHold();
      } else if (e.key === 'ArrowRight' && isOpen && currentIdx < ENTRIES.length - 1) {
        playPaperSound('turn');
        renderPage(currentIdx + 1, 'next');
      } else if (e.key === 'ArrowLeft' && isOpen && currentIdx > 0) {
        playPaperSound('turn');
        renderPage(currentIdx - 1, 'prev');
      } else if (e.key === 'Escape' && isOpen) {
        closeBook();
      }
    });

    window.addEventListener('keyup', (e) => {
      if (e.code === 'Space') {
        e.preventDefault();
        endHold();
      }
    });

    // Init first page silently
    const shelfEls = {
      section: document.getElementById('shelfSection'),
      spines: document.getElementById('shelfSpines'),
      meta: document.getElementById('shelfMeta'),
      coverOwner: document.getElementById('coverOwner'),
      coverSub: document.getElementById('coverSub'),
      footerCount: document.getElementById('footerCount'),
    };

    function applyBookTheme(themeKey) {
      const t = THEMES_MAP[themeKey] || THEMES_MAP.navy;
      const root = document.documentElement.style;
      root.setProperty('--page-bg', t.page_bg);
      root.setProperty('--cover-bg', t.cover_bg);
      root.setProperty('--cover-grad', t.cover_grad);
      root.setProperty('--cover-border', t.cover_border);
      root.setProperty('--accent', t.accent);
      root.setProperty('--accent-soft', t.accent_soft);
      root.setProperty('--btn-bg', t.btn_bg);
      root.setProperty('--btn-hover', t.btn_hover);
      root.setProperty('--btn-text', t.btn_text);
      root.setProperty('--ribbon-top', t.ribbon_top);
      root.setProperty('--ribbon-mid', t.ribbon_mid);
      root.setProperty('--ribbon-bot', t.ribbon_bot);
      document.body.className = 'theme-' + themeKey;
    }

    function updateShelfMeta(idx) {
      const b = BOOKS[idx] || BOOKS[activeBookIdx];
      if (!b || !shelfEls.meta) return;
      shelfEls.meta.textContent = `${b.title} · ${b.tagline || '默念所惑 · 随缘翻开'} · ${b.entries.length} 页`;
    }

    function selectBookFromShelf(idx) {
      if (idx === activeBookIdx) {
        window.scrollTo({ top: 0, behavior: 'smooth' });
        return;
      }
      if (isOpen) {
        isOpen = false;
        els.book.classList.remove('is-open');
      }
      activeBookIdx = idx;
      const b = BOOKS[idx];
      BOOK_TITLE = b.title;
      ENTRIES = b.entries;
      recentIndices.length = 0;
      currentIdx = 0;
      showSource = false;
      document.title = b.title;
      applyBookTheme(b.theme);
      if (shelfEls.coverOwner) {
        shelfEls.coverOwner.textContent = b.owner ? `${b.owner}的` : '';
        shelfEls.coverOwner.style.display = b.owner ? '' : 'none';
      }
      if (shelfEls.coverSub) {
        shelfEls.coverSub.textContent = b.tagline || '默念所惑 · 随缘翻开';
      }
      if (shelfEls.footerCount) {
        shelfEls.footerCount.textContent = `共收录 ${b.entries.length} 页真实原话 · 桌面端可按住 Space 寻觅答案`;
      }
      renderPage(0, null);
      syncOpenUI();
      renderShelf();
      playPaperSound('turn');
      window.scrollTo({ top: 0, behavior: 'smooth' });
    }

    function renderShelf() {
      if (!shelfEls.section || !shelfEls.spines || BOOKS.length <= 1) return;
      shelfEls.section.classList.remove('hidden');
      updateShelfMeta(activeBookIdx);
      const heights = [198, 208, 192, 202, 212, 196];
      const widths = [48, 46, 44, 44, 48, 44];
      shelfEls.spines.innerHTML = '';

      const leftEnd = document.createElement('div');
      leftEnd.className = 'shelf-bookend';
      shelfEls.spines.appendChild(leftEnd);

      BOOKS.forEach((b, idx) => {
        const t = THEMES_MAP[b.theme] || THEMES_MAP.navy;
        const isLight = b.theme === 'linen';
        const isSelected = idx === activeBookIdx;
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'spine-btn' + (isSelected ? ' active' : '');
        btn.style.width = widths[idx % widths.length] + 'px';
        btn.style.height = heights[idx % heights.length] + 'px';
        btn.title = `取下《${b.title}》`;
        const nameSize = (b.owner || '答案').length >= 4 ? '12.5px' : '14.5px';
        const nameColor = isLight ? '#4A371D' : '#F3DEAA';
        btn.innerHTML = `
          <div class="spine-pages-top"></div>
          <div class="spine-body" style="background-color:${t.cover_bg};background-image:linear-gradient(90deg,rgba(0,0,0,0.28) 0%,rgba(255,255,255,0.09) 22%,rgba(255,255,255,0.02) 55%,rgba(0,0,0,0.34) 100%),${t.cover_grad};border-color:${t.cover_border};">
            <div class="spine-bands">
              <div class="spine-band-thick" style="background:${t.accent};"></div>
              <div class="spine-band-thin" style="background:${t.accent};"></div>
            </div>
            <span class="spine-name serif" style="font-size:${nameSize};color:${nameColor};">${b.owner || '答案'}</span>
            <div class="spine-bands" style="align-items:center;gap:4px;">
              <span class="spine-count mono" style="color:${t.accent_soft};">${isSelected ? '●' : b.entries.length}</span>
              <div class="spine-band-thin" style="width:100%;background:${t.accent};"></div>
              <div class="spine-band-thick" style="width:100%;background:${t.accent};"></div>
            </div>
          </div>
        `;
        btn.addEventListener('mouseenter', () => updateShelfMeta(idx));
        btn.addEventListener('mouseleave', () => updateShelfMeta(activeBookIdx));
        btn.addEventListener('click', () => selectBookFromShelf(idx));
        shelfEls.spines.appendChild(btn);
      });

      const rightEnd = document.createElement('div');
      rightEnd.className = 'shelf-bookend right';
      shelfEls.spines.appendChild(rightEnd);
    }

    if (shelfEls.coverOwner && !BOOKS[0].owner) {
      shelfEls.coverOwner.style.display = 'none';
    }
    renderPage(0, null);
    syncOpenUI();
    renderShelf();
  </script>
</body>
</html>
"""


BUILTIN_MASTERS = [
    ("zhang-yiming.json", "张一鸣", "navy", "逃逸平庸的重力"),
    ("naval.json", "纳瓦尔", "linen", "平静是静止的幸福"),
    ("steve-jobs.json", "乔布斯", "obsidian", "对一千件事说不"),
    ("charlie-munger.json", "查理·芒格", "burgundy", "反过来想，总是反过来想"),
    ("elon-musk.json", "马斯克", "slate", "物理定律是唯一规则"),
]


def _normalize_entries(entries):
    normalized = []
    for idx, item in enumerate(entries, start=1):
        text = str(item.get("text", "")).strip()
        if not text:
            continue
        normalized.append(
            {
                "page": int(item.get("page") or idx),
                "text": text,
                "source": str(item.get("source", "")).strip(),
            }
        )
    return normalized


def _load_builtin_masters(exclude_owner=""):
    masters_dir = os.path.join(
        os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        "assets",
        "masters",
    )
    if not os.path.isdir(masters_dir):
        return []
    result = []
    for filename, owner, theme_key, tagline in BUILTIN_MASTERS:
        if exclude_owner and owner == exclude_owner:
            continue
        path = os.path.join(masters_dir, filename)
        if not os.path.isfile(path):
            continue
        with open(path, "r", encoding="utf-8") as f:
            raw = json.load(f)
        entries = _normalize_entries(raw)
        if entries:
            result.append(
                {
                    "owner": owner,
                    "title": f"{owner}的答案之书",
                    "theme": theme_key,
                    "tagline": tagline,
                    "entries": entries,
                }
            )
    return result


def build_html(entries, owner="", theme_key="navy", include_shelf=True):
    safe_theme = theme_key if theme_key in THEMES else "navy"
    theme = THEMES[safe_theme]
    owner_clean = (owner or "").strip()
    book_title = f"{owner_clean}的答案之书" if owner_clean else "答案之书"
    owner_text = f"{html.escape(owner_clean)}的" if owner_clean else ""

    normalized = _normalize_entries(entries)
    if not normalized:
        raise ValueError("输入文件中没有有效的句子（至少需要 1 条包含 text 的记录）。")

    books = [
        {
            "owner": owner_clean,
            "title": book_title,
            "theme": safe_theme,
            "tagline": "默念所惑 · 随缘翻开",
            "entries": normalized,
        }
    ]
    if include_shelf:
        books.extend(_load_builtin_masters(exclude_owner=owner_clean))

    out = HTML_TEMPLATE
    replacements = {
        "__PAGE_TITLE__": html.escape(book_title),
        "__THEME_KEY__": safe_theme,
        "__PAGE_BG__": theme["page_bg"],
        "__COVER_BG__": theme["cover_bg"],
        "__COVER_GRAD__": theme["cover_grad"],
        "__COVER_BORDER__": theme["cover_border"],
        "__ACCENT__": theme["accent"],
        "__ACCENT_SOFT__": theme["accent_soft"],
        "__BTN_BG__": theme["btn_bg"],
        "__BTN_HOVER__": theme["btn_hover"],
        "__BTN_TEXT__": theme["btn_text"],
        "__RIBBON_TOP__": theme["ribbon_top"],
        "__RIBBON_MID__": theme["ribbon_mid"],
        "__RIBBON_BOT__": theme["ribbon_bot"],
        "__OWNER_TEXT__": owner_text,
        "__TOTAL_PAGES__": str(len(normalized)),
        "__THEMES_JSON__": json.dumps(THEMES, ensure_ascii=False).replace("</", "<\\/"),
        "__BOOKS_JSON__": json.dumps(books, ensure_ascii=False).replace("</", "<\\/"),
    }
    for k, v in replacements.items():
        out = out.replace(k, v)
    return out, len(normalized), book_title, len(books)


def main():
    parser = argparse.ArgumentParser(description="生成个人定制版单文件《答案之书》HTML（默认内置其他人的答案之书立式书脊藏书架）")
    parser.add_argument("--input", required=True, help="原话库 JSON 文件路径")
    parser.add_argument("--owner", default="", help="自定义主人名字（如：阿宁），留空则为纯《答案之书》")
    parser.add_argument("--theme", default="navy", choices=list(THEMES.keys()), help="封面风格：navy / burgundy / linen / obsidian / slate")
    parser.add_argument("--no-shelf", action="store_true", help="关闭底部「其他人的答案之书」立式书脊藏书架，仅生成纯净单本")
    parser.add_argument("--output", required=True, help="输出的独立 HTML 文件路径")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8") as f:
        entries = json.load(f)

    html_content, count, title, total_books = build_html(
        entries,
        owner=args.owner,
        theme_key=args.theme,
        include_shelf=not args.no_shelf,
    )
    out_dir = os.path.dirname(os.path.abspath(args.output))
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(args.output, "w", encoding="utf-8") as f:
        f.write(html_content)

    shelf_note = f" + 藏书架共 {total_books} 册" if total_books > 1 else ""
    print(f"OK: 已生成《{title}》（共 {count} 页{shelf_note}） -> {os.path.abspath(args.output)}")


if __name__ == "__main__":
    main()
