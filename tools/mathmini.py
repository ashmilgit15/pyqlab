#!/usr/bin/env python3
"""Tiny math renderer for the PYQ Lab content.

Content syntax (inside JSON strings):

    Plain HTML is allowed and passed through.
    $ ... $    inline math   -> <span class="m">...</span>
    $$ ... $$  display math  -> <div class="eq">...</div>

Inside math, a deliberately small LaTeX-ish subset is supported:

    \\frac{a}{b}  \\sqrt{x}  x^{2}  x_{1}
    \\vec{r}  \\bar{v}  \\hat{i}
    \\int_{a}^{b}  \\sum
    \\text{words}  \\mathrm{d}
    \\left(  \\right)  \\times  \\cdot  \\pm  \\to  \\Rightarrow
    \\approx  \\propto  \\infty  \\partial  \\circ
    Greek names: \\alpha \\beta \\theta \\omega \\Delta ...

Anything unknown raises an error at build time, so no broken math ships.
"""

from __future__ import annotations

import re
import unicodedata


GREEK = {
    "alpha": "α", "beta": "β", "gamma": "γ", "Gamma": "Γ",
    "delta": "δ", "Delta": "Δ", "epsilon": "ε", "varepsilon": "ε",
    "zeta": "ζ", "eta": "η", "theta": "θ", "Theta": "Θ", "vartheta": "ϑ",
    "iota": "ι", "kappa": "κ", "lambda": "λ", "Lambda": "Λ",
    "mu": "μ", "nu": "ν", "xi": "ξ", "Xi": "Ξ",
    "pi": "π", "Pi": "Π", "rho": "ρ", "sigma": "σ", "Sigma": "Σ",
    "tau": "τ", "upsilon": "υ", "Upsilon": "Υ",
    "phi": "φ", "varphi": "φ", "Phi": "Φ",
    "chi": "χ", "psi": "ψ", "Psi": "Ψ", "omega": "ω", "Omega": "Ω",
}

SYMBOLS = {
    "times": "×", "cdot": "·", "pm": "±", "mp": "∓",
    "to": "→", "rightarrow": "→", "leftarrow": "←", "gets": "←",
    "longrightarrow": "⟶", "mapsto": "↦",
    "Rightarrow": "⇒", "Leftarrow": "⇐", "leftrightarrow": "↔",
    "Leftrightarrow": "⇔", "implies": "⟹", "impliedby": "⟸", "iff": "⟺",
    "approx": "≈", "neq": "≠", "leq": "≤", "le": "≤", "geq": "≥", "ge": "≥",
    "nleq": "≰", "ngeq": "≱",
    "gg": "≫", "ll": "≪", "simeq": "≃", "equiv": "≡", "sim": "∼",
    "lt": "&lt;", "gt": "&gt;", "propto": "∝", "infty": "∞",
    "partial": "∂", "nabla": "∇", "circ": "°", "degree": "°", "comp": "∘",
    "prime": "′", "ldots": "…", "dots": "…", "cdots": "⋯",
    "perp": "⊥", "parallel": "∥", "mid": "∣",
    "angle": "∠", "therefore": "∴", "because": "∵",
    "in": "∈", "notin": "∉", "ni": "∋",
    "cup": "∪", "cap": "∩", "setminus": "∖",
    "emptyset": "∅", "varnothing": "∅",
    "subset": "⊂", "subseteq": "⊆", "supset": "⊃", "supseteq": "⊇",
    "subsetneq": "⊊", "supsetneq": "⊋",
    "forall": "∀", "exists": "∃", "nexists": "∄",
    "neg": "¬", "land": "∧", "lor": "∨",
    "lbrace": "{", "rbrace": "}",
    "langle": "⟨", "rangle": "⟩",
    "lfloor": "⌊", "rfloor": "⌋",
    "lceil": "⌈", "rceil": "⌉",
    "sum": "∑", "prod": "∏", "int": "∫", "oint": "∮",
    "hbar": "ℏ", "ell": "ℓ",
    "sin": "sin", "cos": "cos", "tan": "tan", "cot": "cot",
    "sec": "sec", "csc": "csc", "log": "log", "ln": "ln",
    "exp": "exp", "lim": "lim", "max": "max", "min": "min",
    "det": "det", "mod": "mod",
}

MOPS = {
    "sin", "cos", "tan", "cot", "sec", "csc",
    "log", "ln", "exp", "max", "min", "det", "mod",
}

BLACKBOARD = {"R": "ℝ", "N": "ℕ", "Z": "ℤ", "Q": "ℚ", "C": "ℂ"}

DELIM_COMMANDS = {
    "lbrace": "{",
    "rbrace": "}",
    "langle": "⟨",
    "rangle": "⟩",
    "lfloor": "⌊",
    "rfloor": "⌋",
    "lceil": "⌈",
    "rceil": "⌉",
    "lvert": "|",
    "rvert": "|",
    "lVert": "‖",
    "rVert": "‖",
}

SPACES = {",": "\u2009", ";": "\u2005", ":": "\u2005", "!": "", "quad": "\u2003", "qquad": "\u2003\u2003"}

_PUA_RE = re.compile(r"[\uE000-\uF8FF]")


class MathError(ValueError):
    pass


def _check_pua(text: str) -> None:
    match = _PUA_RE.search(text)
    if match:
        ch = match.group(0)
        raise MathError(f"unmapped PUA character U+{ord(ch):04X}")


def _normalize_math_char(ch: str) -> str:
    code = ord(ch)
    if code == 0x210E:
        return "h"
    if (0x1D400 <= code <= 0x1D6A3) or (0x1D7CE <= code <= 0x1D7FF):
        return unicodedata.normalize("NFKC", ch)
    return ch


def _read_group(src: str, i: int) -> tuple[str, int]:
    """Read a balanced {...} group starting at src[i] == '{'."""
    if i >= len(src) or src[i] != "{":
        raise MathError(f"expected '{{' at {i}: {src[i:i+20]!r}")
    depth = 0
    start = i + 1
    while i < len(src):
        ch = src[i]
        if ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                return src[start:i], i + 1
        elif ch == "\\":
            i += 1  # skip escaped char so \{ does not affect depth
        i += 1
    raise MathError("unbalanced braces")


def _read_bracket(src: str, i: int) -> tuple[str, int]:
    """Read a balanced [...] optional argument starting at src[i] == '['."""
    if i >= len(src) or src[i] != "[":
        raise MathError(f"expected '[' at {i}: {src[i:i+20]!r}")
    bracket_depth = 0
    brace_depth = 0
    start = i + 1
    while i < len(src):
        ch = src[i]
        if ch == "\\":
            i += 2
            continue
        if ch == "{":
            brace_depth += 1
        elif ch == "}":
            brace_depth = max(0, brace_depth - 1)
        elif ch == "[" and brace_depth == 0:
            bracket_depth += 1
        elif ch == "]" and brace_depth == 0:
            bracket_depth -= 1
            if bracket_depth == 0:
                return src[start:i], i + 1
        i += 1
    raise MathError("unbalanced brackets")


def _read_arg(src: str, i: int) -> tuple[str, int]:
    """Read one argument: a {...} group, a \\command, or a single char."""
    while i < len(src) and src[i] == " ":
        i += 1
    if i >= len(src):
        raise MathError("missing argument")
    if src[i] == "{":
        return _read_group(src, i)
    if src[i] == "\\":
        j = i + 1
        while j < len(src) and src[j].isalpha():
            j += 1
        return src[i:j], j
    return src[i], i + 1


def _find_end_cases(src: str, i: int) -> tuple[str, int]:
    """Scan from i after \\begin{cases} to its matching \\end{cases}."""
    depth = 1
    k = i
    n = len(src)
    while k < n:
        if src[k] == "\\":
            if k + 1 < n and src[k + 1].isalpha():
                m = k + 1
                while m < n and src[m].isalpha():
                    m += 1
                cmd = src[k + 1:m]
                if cmd in ("begin", "end"):
                    p = m
                    while p < n and src[p] == " ":
                        p += 1
                    if p < n and src[p] == "{":
                        env, after = _read_group(src, p)
                        if env.strip() == "cases":
                            depth += 1 if cmd == "begin" else -1
                            if depth == 0:
                                return src[i:k], after
                        k = after
                        continue
                k = m
                continue
            k += 2
            continue
        k += 1
    raise MathError("missing \\end{cases}")


def _split_cases(body: str) -> list[list[str]]:
    """Split a cases environment body into rows of 1 or 2 cells."""
    rows: list[list[str]] = []
    cur_row: list[str] = []
    buf: list[str] = []
    brace_depth = 0
    k = 0
    n = len(body)
    while k < n:
        ch = body[k]
        if ch == "\\":
            if k + 1 < n and body[k + 1] == "\\" and brace_depth == 0:
                cur_row.append("".join(buf).strip())
                rows.append(cur_row)
                cur_row = []
                buf = []
                k += 2
                continue
            buf.append(body[k:k + 2])
            k += 2
            continue
        if ch == "{":
            brace_depth += 1
            buf.append(ch)
        elif ch == "}":
            brace_depth = max(0, brace_depth - 1)
            buf.append(ch)
        elif ch == "&" and brace_depth == 0:
            cur_row.append("".join(buf).strip())
            buf = []
        else:
            buf.append(ch)
        k += 1
    tail = "".join(buf).strip()
    if tail or cur_row:
        cur_row.append(tail)
        rows.append(cur_row)
    rows = [r for r in rows if any(cell for cell in r)]
    if not rows:
        raise MathError("empty cases environment")
    for r in rows:
        if len(r) > 2:
            raise MathError("cases row has more than 2 columns")
    return rows


def _render_math(src: str) -> str:
    _check_pua(src)
    out: list[str] = []
    i = 0
    while i < len(src):
        ch = src[i]
        if ch == "\\":
            j = i + 1
            if j >= len(src):
                raise MathError("trailing backslash")
            if src[j].isalpha():
                k = j
                while k < len(src) and src[k].isalpha():
                    k += 1
                name = src[j:k]
                html, i = _command(name, src, k)
                out.append(html)
            elif src[j] == " ":
                out.append("&nbsp;")
                i = j + 1
            elif src[j] in SPACES:
                out.append(SPACES[src[j]])
                i = j + 1
            elif src[j] == "\\":
                out.append("<br>")
                i = j + 1
            elif src[j] in "{}%$#&_":
                out.append(_escape(src[j]))
                i = j + 1
            elif src[j] == "|":
                out.append("‖")
                i = j + 1
            else:
                raise MathError(f"unknown escape \\{src[j]}")
        elif ch in "^_":
            arg, i = _read_arg(src, i + 1)
            tag = "sup" if ch == "^" else "sub"
            out.append(f"<{tag}>{_render_math(arg)}</{tag}>")
        elif ch == "{":
            group, i = _read_group(src, i)
            out.append(_render_math(group))
        elif ch == "}":
            raise MathError("unexpected '}'")
        elif ch == "&":
            out.append("&amp;")
            i += 1
        elif ch == "<":
            out.append("&lt;")
            i += 1
        elif ch == ">":
            out.append("&gt;")
            i += 1
        else:
            out.append(_escape(_normalize_math_char(ch)))
            i += 1
    return "".join(out)


def _escape(text: str) -> str:
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _command(name: str, src: str, i: int) -> tuple[str, int]:
    if name == "frac":
        num, i = _read_arg(src, i)
        den, i = _read_arg(src, i)
        return (
            '<span class="frac"><span class="num">' + _render_math(num) +
            '</span><span class="den">' + _render_math(den) + "</span></span>",
            i,
        )

    if name == "binom":
        top, i = _read_arg(src, i)
        bot, i = _read_arg(src, i)
        return (
            '<span class="binom"><span class="binom-paren">(</span>'
            '<span class="binom-stack"><span class="binom-top">' + _render_math(top) +
            '</span><span class="binom-bot">' + _render_math(bot) +
            '</span></span><span class="binom-paren">)</span></span>',
            i,
        )

    if name == "sqrt":
        while i < len(src) and src[i] == " ":
            i += 1
        index = None
        if i < len(src) and src[i] == "[":
            index, i = _read_bracket(src, i)
        arg, i = _read_arg(src, i)
        idx_html = (
            '<span class="sqrt-index">' + _render_math(index.strip()) + "</span>"
            if index is not None and index.strip()
            else ""
        )
        return (
            '<span class="sqrt">' + idx_html + '<span class="radical">√</span>'
            '<span class="radicand">' + _render_math(arg) + "</span></span>",
            i,
        )

    if name in ("vec", "overrightarrow"):
        arg, i = _read_arg(src, i)
        return '<span class="vec">' + _render_math(arg) + "</span>", i

    if name in ("bar", "overline"):
        arg, i = _read_arg(src, i)
        return '<span class="bar">' + _render_math(arg) + "</span>", i

    if name in ("hat", "dot", "ddot"):
        arg, i = _read_arg(src, i)
        return f'<span class="{name}">' + _render_math(arg) + "</span>", i

    if name == "overset":
        top, i = _read_arg(src, i)
        base, i = _read_arg(src, i)
        return (
            '<span class="overset"><span class="over">' + _render_math(top) +
            '</span><span class="base">' + _render_math(base) + "</span></span>",
            i,
        )

    if name == "underset":
        bot, i = _read_arg(src, i)
        base, i = _read_arg(src, i)
        return (
            '<span class="underset"><span class="base">' + _render_math(base) +
            '</span><span class="under">' + _render_math(bot) + "</span></span>",
            i,
        )

    if name == "mathbb":
        arg, i = _read_arg(src, i)
        if not arg or any(ch not in BLACKBOARD for ch in arg):
            raise MathError(f"unsupported \\mathbb argument: {arg!r}")
        return "".join(BLACKBOARD[ch] for ch in arg), i

    if name == "mathbf":
        arg, i = _read_arg(src, i)
        return '<span class="mbf">' + _render_math(arg) + "</span>", i

    if name == "mathcal":
        arg, i = _read_arg(src, i)
        return '<span class="mcal">' + _render_math(arg) + "</span>", i

    if name in ("text", "mathrm", "operatorname"):
        arg, i = _read_arg(src, i)
        cls = "mtext" if name == "text" else "mop"
        return '<span class="' + cls + '">' + _escape(arg) + "</span>", i

    if name == "begin":
        env, i = _read_arg(src, i)
        if env.strip() != "cases":
            raise MathError(f"unsupported environment \\begin{{{env}}}")
        body, i = _find_end_cases(src, i)
        rows = _split_cases(body)
        row_html: list[str] = []
        for row in rows:
            cells = '<span class="cases-val">' + _render_math(row[0]) + "</span>"
            if len(row) == 2:
                cells += '<span class="cases-cond">' + _render_math(row[1]) + "</span>"
            row_html.append('<span class="cases-row">' + cells + "</span>")
        return (
            '<span class="cases"><span class="cases-brace" aria-hidden="true">{</span>'
            '<span class="cases-rows">' + "".join(row_html) + "</span></span>",
            i,
        )

    if name == "end":
        raise MathError("unexpected \\end")

    if name in ("int", "sum", "prod", "oint", "lim"):
        lower = upper = None
        while True:
            j = i
            while j < len(src) and src[j] == " ":
                j += 1
            if j < len(src) and src[j] in "_^":
                which = src[j]
                arg, i = _read_arg(src, j + 1)
                if which == "_":
                    lower = arg
                else:
                    upper = arg
            else:
                break
        if name == "lim":
            if not lower and not upper:
                return '<span class="mop">lim</span>', i
            parts = ['<span class="op mop">lim</span>']
            lim = ""
            if upper:
                lim += "<span>" + _render_math(upper) + "</span>"
            if lower:
                lim += "<span>" + _render_math(lower) + "</span>"
            parts.append('<span class="lim">' + lim + "</span>")
            return '<span class="op-limits op-lim">' + "".join(parts) + "</span>", i
        symbol = SYMBOLS.get(name, "")
        parts = [f'<span class="op">{symbol}</span>']
        lim = ""
        if upper:
            lim += "<span>" + _render_math(upper) + "</span>"
        if lower:
            lim += "<span>" + _render_math(lower) + "</span>"
        if lim:
            parts.append('<span class="lim">' + lim + "</span>")
        return '<span class="op-limits">' + "".join(parts) + "</span>", i

    if name in ("left", "right"):
        while i < len(src) and src[i] == " ":
            i += 1
        if i >= len(src):
            raise MathError(f"missing delimiter after \\{name}")
        if src[i] == "\\":
            j = i + 1
            if j >= len(src):
                raise MathError(f"trailing backslash after \\{name}")
            if src[j].isalpha():
                k = j
                while k < len(src) and src[k].isalpha():
                    k += 1
                dname = src[j:k]
                if dname in DELIM_COMMANDS:
                    return DELIM_COMMANDS[dname], k
                raise MathError(f"unknown delimiter \\{dname}")
            if src[j] in "{}":
                return src[j], j + 1
            if src[j] == "|":
                return "‖", j + 1
            raise MathError(f"unknown delimiter \\{src[j]}")
        delim = src[i]
        i += 1
        if delim == ".":
            return "", i
        if delim in "()[]|/<>":
            return _escape(delim), i
        raise MathError(f"unknown delimiter {delim!r}")

    if name in GREEK:
        return GREEK[name], i

    if name in SYMBOLS:
        value = SYMBOLS[name]
        if name in MOPS:
            return '<span class="mop">' + value + "</span>", i
        return value, i

    if name in SPACES:
        return SPACES[name], i

    raise MathError(f"unknown command \\{name}")


def _protect_html(text: str) -> str:
    # Content HTML is trusted; only protect the math delimiters.
    return text


def render(text: str) -> str:
    """Render a content string (HTML + $math$ + $$math$$) to HTML."""
    if text is None:
        return ""
    _check_pua(text)

    # A display equation cannot live inside <p> (block inside paragraph).
    # Split any paragraph that contains $$...$$ into paragraph / equation /
    # paragraph fragments before the math is rendered.
    def split_paragraph(match: re.Match) -> str:
        inner = match.group(1)
        if "$$" not in inner:
            return "<p>" + inner + "</p>"
        inner = re.sub(
            r"\$\$(.+?)\$\$",
            lambda m: "</p>$$" + m.group(1) + "$$<p>",
            inner,
            flags=re.S,
        )
        return "<p>" + inner + "</p>"

    text = re.sub(r"<p>(.*?)</p>", split_paragraph, text, flags=re.S)
    text = re.sub(r"<p>\s*</p>", "", text)

    placeholders: list[str] = []

    def stash(html: str) -> str:
        placeholders.append(html)
        return f"\x00{len(placeholders) - 1}\x00"

    # display math first
    def display(match: re.Match) -> str:
        return stash('<div class="eq">' + _render_math(match.group(1).strip()) + "</div>")

    text = re.sub(r"\$\$(.+?)\$\$", display, text, flags=re.S)

    def inline(match: re.Match) -> str:
        return stash('<span class="m">' + _render_math(match.group(1).strip()) + "</span>")

    text = re.sub(r"\$(.+?)\$", inline, text, flags=re.S)

    for idx, html in enumerate(placeholders):
        text = text.replace(f"\x00{idx}\x00", html)

    return text
