#!/usr/bin/env python3
"""
OpenRouter Free Models — Premium CLI Menu
Tema: Pink / Cyan / Dark Premium (Terminal UI)
"""

import json
import urllib.request
import urllib.error
import os
import ssl
import sys
import shutil

OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")

# ── ANSI Colors ──────────────────────────────────────────────
class C:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    DIM     = "\033[2m"
    ITALIC  = "\033[3m"
    UNDER   = "\033[4m"

    PINK    = "\033[38;2;255;45;120m"
    PINK_BG = "\033[48;2;255;45;120m"
    CYAN    = "\033[38;2;0;229;255m"
    CYAN_BG = "\033[48;2;0;229;255m"
    PURPLE  = "\033[38;2;180;77;255m"
    GREEN   = "\033[38;2;0;255;136m"
    YELLOW  = "\033[38;2;255;200;50m"
    RED     = "\033[38;2;255;60;60m"
    WHITE   = "\033[38;2;240;240;255m"
    GRAY    = "\033[38;2;136;136;170m"
    DARK    = "\033[38;2;85;85;119m"
    BG      = "\033[48;2;10;10;15m"
    BG2     = "\033[48;2;15;15;26m"

def gradient_text(text, c1, c2):
    """Simple two-color gradient for text."""
    r1,g1,b1 = c1
    r2,g2,b2 = c2
    result = ""
    n = len(text)
    for i, ch in enumerate(text):
        if ch == ' ':
            result += ch
            continue
        t = i / max(n - 1, 1)
        r = int(r1 + (r2 - r1) * t)
        g = int(g1 + (g2 - g1) * t)
        b = int(b1 + (b2 - b1) * t)
        result += f"\033[38;2;{r};{g};{b}m{ch}"
    return result + C.RESET

def clear():
    os.system('clear' if os.name != 'nt' else 'cls')

def term_width():
    return shutil.get_terminal_size((100, 30)).columns

def center(text, w=None):
    w = w or term_width()
    # Strip ANSI for length calculation
    import re
    clean = re.sub(r'\033\[[^m]*m', '', text)
    pad = max(0, (w - len(clean)) // 2)
    return ' ' * pad + text

def hr(char='─', color=C.DARK):
    w = term_width()
    return f"{color}{char * w}{C.RESET}"

def box_top(w=60):
    return f"  {C.PINK}╔{'═' * w}╗{C.RESET}"

def box_bottom(w=60):
    return f"  {C.PINK}╚{'═' * w}╝{C.RESET}"

def box_line(text, w=60):
    import re
    clean = re.sub(r'\033\[[^m]*m', '', text)
    pad = max(0, w - len(clean))
    return f"  {C.PINK}║{C.RESET} {text}{' ' * pad}{C.PINK}║{C.RESET}"

def box_empty(w=60):
    return f"  {C.PINK}║{' ' * w}║{C.RESET}"

# ── Banner ────────────────────────────────────────────────────
def print_banner():
    clear()
    w = term_width()
    bw = min(70, w - 4)

    print()
    print(center(box_top(bw)))
    print(center(box_empty(bw)))

    logo = gradient_text("  ⚡ OPENROUTER ⚡  ", (255, 45, 120), (0, 229, 255))
    sub = f"{C.GRAY}  Premium Free AI Models Browser{C.RESET}"
    ver = f"{C.DARK}  v1.0 — Pink & Cyan Edition{C.RESET}"

    print(center(box_line(logo, bw)))
    print(center(box_line(sub, bw)))
    print(center(box_line(ver, bw)))
    print(center(box_empty(bw)))
    print(center(box_bottom(bw)))
    print()

# ── Fetch Models ──────────────────────────────────────────────
def fetch_free_models():
    ctx = ssl.create_default_context()
    url = "https://openrouter.ai/api/v1/models"
    req = urllib.request.Request(url, headers={
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    })
    with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
        data = json.loads(resp.read().decode())

    all_models = data.get("data", [])
    free_models = []
    for m in all_models:
        pricing = m.get("pricing", {})
        try:
            p = float(pricing.get("prompt", "1"))
            c = float(pricing.get("completion", "1"))
        except (ValueError, TypeError):
            continue
        if p == 0 and c == 0:
            free_models.append(m)
    return free_models

def get_category(model):
    i = model['id'].lower()
    d = (model.get('description') or '').lower()
    if 'vision' in i or 'vision' in d or 'multimodal' in d: return 'vision'
    if 'code' in i or 'coder' in i or 'code' in d or 'coding' in d: return 'code'
    if 'reason' in i or 'r1' in i or 'thinking' in i or 'reasoning' in d: return 'reasoning'
    return 'chat'

def format_ctx(ctx):
    if not ctx: return '—'
    if ctx >= 1000000: return f"{ctx/1000000:.1f}M"
    if ctx >= 1000: return f"{ctx//1000}K"
    return str(ctx)

# ── Menu ──────────────────────────────────────────────────────
def print_menu():
    bw = min(70, term_width() - 4)
    print(center(f"{C.CYAN}┌{'─' * bw}┐{C.RESET}"))
    print(center(f"{C.CYAN}│{'MENU':^{bw}}│{C.RESET}"))
    print(center(f"{C.CYAN}├{'─' * bw}┤{C.RESET}"))

    items = [
        (f"{C.PINK}1{C.RESET}", f"{C.WHITE}📋  Lihat Semua Model Gratis{C.RESET}"),
        (f"{C.CYAN}2{C.RESET}", f"{C.WHITE}🔍  Cari Model{C.RESET}"),
        (f"{C.PINK}3{C.RESET}", f"{C.WHITE}💬  Filter: Chat Models{C.RESET}"),
        (f"{C.CYAN}4{C.RESET}", f"{C.WHITE}💻  Filter: Code Models{C.RESET}"),
        (f"{C.PINK}5{C.RESET}", f"{C.WHITE}🧠  Filter: Reasoning Models{C.RESET}"),
        (f"{C.CYAN}6{C.RESET}", f"{C.WHITE}👁  Filter: Vision Models{C.RESET}"),
        (f"{C.PINK}7{C.RESET}", f"{C.WHITE}📊  Statistik Provider{C.RESET}"),
        (f"{C.CYAN}8{C.RESET}", f"{C.WHITE}🌐  Buka Web Browser (GUI){C.RESET}"),
        (f"{C.RED}0{C.RESET}", f"{C.WHITE}🚪  Keluar{C.RESET}"),
    ]

    for key, label in items:
        line = f"  {key}  {label}"
        import re
        clean = re.sub(r'\033\[[^m]*m', '', line)
        pad = max(0, bw - len(clean) + 2)
        print(center(f"{C.CYAN}│{C.RESET}{line}{' ' * pad}{C.CYAN}│{C.RESET}"))

    print(center(f"{C.CYAN}└{'─' * bw}┘{C.RESET}"))
    print()

def print_model_card(idx, m, total):
    cat = get_category(m)
    ctx = format_ctx(m.get('context_length') or m.get('contextLength'))
    desc = (m.get('description') or 'No description')[:80]
    name_parts = m['id'].split('/')
    provider = name_parts[0]
    model_name = '/'.join(name_parts[1:])

    cat_colors = {
        'chat': C.PINK,
        'code': C.CYAN,
        'reasoning': C.PURPLE,
        'vision': C.GREEN,
    }
    cat_emoji = {
        'chat': '💬',
        'code': '💻',
        'reasoning': '🧠',
        'vision': '👁',
    }
    cc = cat_colors.get(cat, C.GRAY)
    ce = cat_emoji.get(cat, '📦')

    bw = min(68, term_width() - 6)
    print(f"  {C.PINK}┌{'─' * bw}┐{C.RESET}")
    header = f" {C.BOLD}{C.WHITE}{model_name}{C.RESET} {C.DARK}({provider}){C.RESET}"
    import re
    hlen = len(re.sub(r'\033\[[^m]*m', '', header))
    print(f"  {C.PINK}│{C.RESET}{header}{' ' * max(0, bw - hlen)}{C.PINK}│{C.RESET}")
    print(f"  {C.PINK}├{'─' * bw}┤{C.RESET}")
    print(f"  {C.PINK}│{C.RESET}  {C.CYAN}ID:{C.RESET}      {C.WHITE}{m['id']}{C.RESET}")
    print(f"  {C.PINK}│{C.RESET}  {cc}{ce} Type:{C.RESET}    {cc}{cat}{C.RESET}")
    print(f"  {C.PINK}│{C.RESET}  {C.GREEN}📏 Context:{C.RESET} {C.WHITE}{ctx}{C.RESET}")
    print(f"  {C.PINK}│{C.RESET}  {C.GRAY}{desc}{C.RESET}")
    print(f"  {C.PINK}│{C.RESET}  {C.DARK}{idx}/{total}{C.RESET}")
    print(f"  {C.PINK}└{'─' * bw}┘{C.RESET}")
    print()

def print_models_list(models, title="Model Gratis"):
    bw = min(70, term_width() - 4)
    print()
    print(center(f"{C.PINK}{'═' * bw}{C.RESET}"))
    t = f"  {title} ({len(models)} model)"
    import re
    tlen = len(re.sub(r'\033\[[^m]*m', '', t))
    print(center(f"{t}{' ' * max(0, bw - tlen)}{C.RESET}"))
    print(center(f"{C.PINK}{'═' * bw}{C.RESET}"))
    print()

    for i, m in enumerate(models, 1):
        print_model_card(i, m, len(models))
        if i % 5 == 0 and i < len(models):
            input(f"  {C.DARK}── Tekan Enter untuk lanjut...{C.RESET}")
            print()

def print_stats(models):
    from collections import Counter
    providers = Counter(m['id'].split('/')[0] for m in models)
    cats = Counter(get_category(m) for m in models)

    bw = min(70, term_width() - 4)
    print()
    print(center(f"{C.CYAN}{'═' * bw}{C.RESET}"))
    center_text = "  📊 Statistik Model Gratis"
    import re
    ctlen = len(re.sub(r'\033\[[^m]*m', '', center_text))
    print(center(f"{center_text}{' ' * max(0, bw - ctlen)}{C.RESET}"))
    print(center(f"{C.CYAN}{'═' * bw}{C.RESET}"))
    print()

    print(center(f"  {C.PINK}Total Model Gratis:{C.RESET} {C.BOLD}{C.WHITE}{len(models)}{C.RESET}"))
    print()

    print(center(f"  {C.CYAN}── Berdasarkan Provider ──{C.RESET}"))
    for prov, count in providers.most_common(20):
        bar = '█' * min(count, 30)
        line = f"  {C.WHITE}{prov:<25}{C.RESET} {C.PINK}{bar}{C.RESET} {C.CYAN}{count}{C.RESET}"
        print(center(line))

    print()
    print(center(f"  {C.PURPLE}── Berdasarkan Kategori ──{C.RESET}"))
    cat_labels = {'chat': '💬 Chat', 'code': '💻 Code', 'reasoning': '🧠 Reasoning', 'vision': '👁 Vision'}
    for cat, count in cats.most_common():
        label = cat_labels.get(cat, cat)
        bar = '█' * min(count, 30)
        line = f"  {C.WHITE}{label:<25}{C.RESET} {C.PURPLE}{bar}{C.RESET} {C.CYAN}{count}{C.RESET}"
        print(center(line))
    print()

# ── Main Loop ─────────────────────────────────────────────────
def main():
    print_banner()
    print(center(f"  {C.DARK}Memuat model dari OpenRouter...{C.RESET}"))

    try:
        models = fetch_free_models()
    except Exception as e:
        print(center(f"  {C.RED}Error: {e}{C.RESET}"))
        print(center(f"  {C.DARK}Pastikan OPENROUTER_API_KEY sudah di-set.{C.RESET}"))
        sys.exit(1)

    print(center(f"  {C.GREEN}✓ {len(models)} model gratis ditemukan!{C.RESET}"))
    print()

    while True:
        print_menu()
        try:
            choice = input(f"  {C.PINK}➤{C.RESET} {C.WHITE}Pilih menu:{C.RESET} ").strip()
        except (EOFError, KeyboardInterrupt):
            print(f"\n  {C.DARK}Sampai jumpa! 👋{C.RESET}")
            break

        if choice == '1':
            print_models_list(models, "Semua Model Gratis")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '2':
            query = input(f"  {C.CYAN}🔍 Cari:{C.RESET} ").strip().lower()
            if query:
                filtered = [m for m in models if query in m['id'].lower() or query in (m.get('description') or '').lower()]
                print_models_list(filtered, f"Hasil Pencarian: '{query}'")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '3':
            filtered = [m for m in models if get_category(m) == 'chat']
            print_models_list(filtered, "Chat Models")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '4':
            filtered = [m for m in models if get_category(m) == 'code']
            print_models_list(filtered, "Code Models")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '5':
            filtered = [m for m in models if get_category(m) == 'reasoning']
            print_models_list(filtered, "Reasoning Models")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '6':
            filtered = [m for m in models if get_category(m) == 'vision']
            print_models_list(filtered, "Vision Models")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '7':
            print_stats(models)
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '8':
            print(f"\n  {C.CYAN}Buka browser dan akses:{C.RESET}")
            print(f"  {C.WHITE}http://localhost:8080{C.RESET}")
            print(f"  {C.DARK}(Pastikan server web sudah jalan: python3 app.py){C.RESET}\n")
            input(f"  {C.DARK}── Tekan Enter untuk kembali...{C.RESET}")

        elif choice == '0':
            print(f"\n  {C.PINK}Sampai jumpa! 👋✨{C.RESET}\n")
            break

        print_banner()
        print(center(f"  {C.GREEN}✓ {len(models)} model gratis tersedia{C.RESET}"))
        print()

if __name__ == '__main__':
    main()
