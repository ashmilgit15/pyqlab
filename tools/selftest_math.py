#!/usr/bin/env python3
"""Self-test for tools/mathmini.py, css/math.css, and tools/validate.py.

    python tools/selftest_math.py
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import build  # noqa: E402
import mathmini  # noqa: E402
import validate  # noqa: E402


def assert_raises_math(expr: str, label: str, via_render: bool = True) -> None:
    try:
        if via_render:
            mathmini.render(expr)
        else:
            mathmini._render_math(expr)
    except mathmini.MathError:
        return
    raise AssertionError(f"expected MathError for {label}: {expr!r}")


def test_every_table_command() -> None:
    for name, expected in mathmini.GREEK.items():
        got = mathmini.render(f"$\\{name}$")
        assert got == f'<span class="m">{expected}</span>', f"\\{name}: {got!r}"

    for name, expected in mathmini.SYMBOLS.items():
        got = mathmini.render(f"$\\{name}$")
        if name in mathmini.MOPS or name == "lim":
            want = f'<span class="m"><span class="mop">{expected}</span></span>'
        elif name in ("int", "sum", "prod", "oint"):
            want = f'<span class="m"><span class="op-limits"><span class="op">{expected}</span></span></span>'
        else:
            want = f'<span class="m">{expected}</span>'
        assert got == want, f"\\{name}: got {got!r}, want {want!r}"

    for name, expected in mathmini.SPACES.items():
        cmd = f"\\{name}"
        sep = " " if name.isalpha() else ""
        got = mathmini.render(f"$a{cmd}{sep}b$")
        assert got == f'<span class="m">a{expected}{sep}b</span>', f"{cmd}: {got!r}"

    for key, expected in mathmini.BLACKBOARD.items():
        got = mathmini.render(f"$\\mathbb{{{key}}}$")
        assert got == f'<span class="m">{expected}</span>', f"\\mathbb{{{key}}}: {got!r}"


def test_regressions() -> None:
    # 1. \lim with and without subscript
    lim_sub = mathmini.render(r"$\lim_{x\to 0}\frac{\sin x}{x} = 1$")
    assert "op-limits" in lim_sub and "op-lim" in lim_sub, lim_sub
    assert '<span class="lim"><span>x→ 0</span></span>' in lim_sub, lim_sub
    assert '<span class="op mop">lim</span>' in lim_sub, lim_sub

    lim_sub_spaced = mathmini.render(r"$\lim_{x \to 0} x$")
    assert '<span class="lim"><span>x → 0</span></span>' in lim_sub_spaced, lim_sub_spaced

    lim_spaced = mathmini.render(r"$\lim _{h \to 0^+} f(h)$")
    assert "h → 0<sup>+</sup>" in lim_spaced, lim_spaced

    lim_bare = mathmini.render(r"$\lim f(x)$")
    assert lim_bare == '<span class="m"><span class="mop">lim</span> f(x)</span>', lim_bare

    # 2. \sqrt[n]{...} optional index and plain \sqrt{...}
    cuberoot = mathmini.render(r"$\sqrt[3]{8} = 2$")
    assert '<span class="sqrt-index">3</span>' in cuberoot, cuberoot
    assert '<span class="radicand">8</span>' in cuberoot, cuberoot
    assert "[" not in cuberoot and "]" not in cuberoot, cuberoot

    nthroot = mathmini.render(r"$\sqrt[n+1]{x^2+1}$")
    assert '<span class="sqrt-index">n+1</span>' in nthroot, nthroot

    plain_sqrt = mathmini.render(r"$\sqrt{x}$")
    assert plain_sqrt == '<span class="m"><span class="sqrt"><span class="radical">√</span><span class="radicand">x</span></span></span>', plain_sqrt

    # 3. \left\{ / \right\} and delimiters
    braces = mathmini.render(r"$\left\{ x \in \mathbb{R} \mid x > 0 \right\}$")
    assert "\\" not in braces, braces
    assert braces == '<span class="m">{ x ∈ ℝ ∣ x &gt; 0 }</span>', braces

    lbrace = mathmini.render(r"$\left\lbrace 1, 2 \right\rbrace$")
    assert lbrace == '<span class="m">{ 1, 2 }</span>', lbrace

    dot_bar = mathmini.render(r"$\left. \frac{dy}{dx} \right|_{x=0}$")
    assert "\\" not in dot_bar and "dx</span></span> |<sub>x=0</sub>" in dot_bar, dot_bar

    norm = mathmini.render(r"$\left\| \vec{a} \right\| = \| \vec{a} \|$")
    assert norm == '<span class="m">‖ <span class="vec">a</span> ‖ = ‖ <span class="vec">a</span> ‖</span>', norm

    angles = mathmini.render(r"$\left\langle u, v \right\rangle + \langle a, b \rangle$")
    assert angles == '<span class="m">⟨ u, v ⟩ + ⟨ a, b ⟩</span>', angles

    floors_ceils = mathmini.render(r"$\left\lfloor x \right\rfloor + \lceil y \rceil + \left\lceil z \right\rceil$")
    assert floors_ceils == '<span class="m">⌊ x ⌋ + ⌈ y ⌉ + ⌈ z ⌉</span>', floors_ceils

    # 4. \begin{cases}...\end{cases}
    cases_html = mathmini.render(
        r"$$f(x) = \begin{cases} x + 1, & \text{if } x \ge 0 \\ -x, & \text{if } x < 0 \end{cases}$$"
    )
    assert '<span class="cases">' in cases_html, cases_html
    assert cases_html.count('<span class="cases-row">') == 2, cases_html
    assert "x ≥ 0" in cases_html and "x &lt; 0" in cases_html, cases_html

    cases_trailing = mathmini.render(r"$\begin{cases} 1 & x > 0 \\ 0 & x = 0 \\ \end{cases}$")
    assert cases_trailing.count('<span class="cases-row">') == 2, cases_trailing

    cases_three_bs = mathmini.render(r"$\begin{cases} 1 \\ 2\\\end{cases}$")
    assert cases_three_bs.count('<span class="cases-row">') == 2, cases_three_bs

    # 5. \binom, \overset, \underset, \dot, \ddot, \mathbf, \mathcal
    binom_html = mathmini.render(r"$\binom{n}{r}$")
    assert '<span class="binom">' in binom_html and 'class="frac"' not in binom_html, binom_html
    assert '<span class="binom-top">n</span><span class="binom-bot">r</span>' in binom_html, binom_html

    over_html = mathmini.render(r"$\overset{\text{def}}{=} \underset{x\to 0}{\lim}$")
    assert '<span class="overset">' in over_html and '<span class="underset">' in over_html, over_html

    accents = mathmini.render(r"$\dot{x} + \ddot{y} + \mathbf{A} + \mathcal{R}$")
    assert '<span class="dot">x</span>' in accents, accents
    assert '<span class="ddot">y</span>' in accents, accents
    assert '<span class="mbf">A</span>' in accents, accents
    assert '<span class="mcal">R</span>' in accents, accents

    # 6. \comp vs \circ
    comp_html = mathmini.render(r"$(f \comp g)(x) \text{ and } 30^\circ$")
    assert "(f ∘ g)(x)" in comp_html and "30<sup>°</sup>" in comp_html, comp_html

    # 7. \mathbb, \implies, \iff, \nexists, \subsetneq, \nleq, \Gamma, \Xi, \Upsilon, \varphi, \vartheta
    logic_html = mathmini.render(
        r"$\forall x \in \mathbb{N}, \exists y \in \mathbb{Z}, \nexists z \in \mathbb{Q}: "
        r"\emptyset = \varnothing \subsetneq A \subseteq B \supset C \supseteq D \supsetneq E, "
        r"x \notin A \setminus B, A \ni x, \neg(p \land q) \iff (\neg p \lor \neg q), "
        r"p \implies q, q \impliedby p, p \Leftrightarrow q, x \mapsto x^2, y \gets x, "
        r"a \le b, b \ge a, a \nleq c, c \ngeq a, x \longrightarrow y, "
        r"\Gamma \Xi \Upsilon \varphi \vartheta$"
    )
    for ch in ("∀", "∃", "∄", "ℕ", "ℤ", "ℚ", "∅", "⊊", "⊆", "⊃", "⊇", "⊋", "∉", "∖", "∋",
               "¬", "∧", "⟺", "∨", "⟹", "⟸", "⇔", "↦", "←", "≤", "≥", "≰", "≱", "⟶",
               "Γ", "Ξ", "Υ", "φ", "ϑ"):
        assert ch in logic_html, f"missing {ch!r} in {logic_html}"

    # 8. Paragraph splitting for display math
    para_eq = mathmini.render("<p>Result: $$x = \\frac{1}{2}$$ done.</p>")
    assert "<p><div" not in para_eq.replace(" ", ""), para_eq
    assert '<div class="eq">' in para_eq, para_eq


def test_errors_and_unicode() -> None:
    # Unknown commands must raise MathError
    assert_raises_math(r"$\unknowncmd$", "unknown command")
    assert_raises_math(r"$\mathbb{X}$", "unsupported \\mathbb")
    assert_raises_math(r"$\begin{matrix}1 & 2 \\ 3 & 4\end{matrix}$", "matrix disallowed")
    assert_raises_math(r"$\begin{array}{cc}1 & 2\end{array}$", "array disallowed")
    assert_raises_math(r"$\begin{cases} 1 & 2 & 3 \end{cases}$", "cases >2 columns")
    assert_raises_math(r"$\begin{cases} 1$", "unclosed cases")
    assert_raises_math(r"$\end{cases}$", "stray end")
    assert_raises_math(r"$\sqrt[3{8}$", "unclosed sqrt bracket")
    assert_raises_math(r"$\left\unknown x \right)$", "unknown delimiter")

    # PUA failure (both inside math and in prose)
    assert_raises_math("$x \uf0b1 y$", "PUA in math")
    assert_raises_math("value \uf070", "PUA in prose")
    assert_raises_math("\ue000", "PUA U+E000")
    assert_raises_math("\uf8ff", "PUA U+F8FF")

    # Targeted Unicode normalization without NFKC mangling of superscripts/fractions
    targeted = mathmini.render("$𝑥 + ℎ$ and $x² − ½$")
    assert '<span class="m">x + h</span>' in targeted, targeted
    assert '<span class="m">x² − ½</span>' in targeted, targeted


def test_validator_and_css() -> None:
    # Validator rejects any surviving \command, not just the old short allow-list
    for bad in (
        "<span>\\mathbb{R}</span>",
        "<span>\\binom{5}{2}</span>",
        "<span>\\lim_{x\\to 0}</span>",
        "<span>\\frac12</span>",
        "<span>\\{1, 2\\}</span>",
    ):
        validate.errors.clear()
        validate.warnings.clear()
        validate.check_fragment("selftest", bad)
        assert validate.errors, f"validator failed to reject {bad!r}"

    validate.errors.clear()
    validate.warnings.clear()
    validate.check_fragment("selftest", mathmini.render(r"$\lim_{x\to 0} \binom{n}{r} \left\{ x \right\}$"))
    assert not validate.errors and not validate.warnings, (validate.errors, validate.warnings)

    # CSS rules and offline check
    css = (ROOT / "css" / "math.css").read_text(encoding="utf-8")
    for selector in (".mop", ".cases", ".binom", ".op-limits.op-lim", ".sqrt > .sqrt-index"):
        assert selector in css, f"missing CSS rule for {selector}"
    assert not re.search(r"https?://", css), "external URL in css/math.css"


def test_chemistry_smoke() -> None:
    chem = "H<sub>2</sub>O, Fe<sup>3+</sup>, ΔG°, ⇌, ⟶, mol<sup>−1</sup>"
    rendered = mathmini.render(chem)
    assert rendered == chem, f"chemistry smoke altered by render(): {rendered!r}"
    assert build.strip_tags("H<sub>2</sub>O") == "H2O"
    assert build.strip_tags("Fe<sup>3+</sup>") == "Fe3+"
    assert build.strip_tags("<p>Water H<sub>2</sub>O</p><p>mol<sup>−1</sup></p>") == "Water H2O mol−1"


def test_physics_smoke() -> None:
    samples = {
        r"$10^{-2}$": '<span class="m">10<sup>-2</sup></span>',
        r"$\vec{F} = m\vec{a}$": '<span class="m"><span class="vec">F</span> = m<span class="vec">a</span></span>',
        r"$\sqrt{2gh}$": '<span class="m"><span class="sqrt"><span class="radical">√</span><span class="radicand">2gh</span></span></span>',
        r"$\theta$": '<span class="m">θ</span>',
        r"$$v^2 = u^2 + 2as$$": '<div class="eq">v<sup>2</sup> = u<sup>2</sup> + 2as</div>',
    }
    for expr, want in samples.items():
        got = mathmini.render(expr)
        assert got == want, f"{expr}: got {got!r}, want {want!r}"
        validate.errors.clear()
        validate.warnings.clear()
        validate.check_fragment("selftest-physics", got)
        assert not validate.errors and not validate.warnings, (expr, validate.errors, validate.warnings)

    # \mathrm{...} passes literal text through (like \text{...}); ensure it builds cleanly
    # and verify the recommended split form renders thin space and superscript.
    unit_lit = mathmini.render(r"$\mathrm{m\,s^{-1}}$")
    assert '<span class="mop">' in unit_lit, unit_lit
    validate.errors.clear()
    validate.warnings.clear()
    validate.check_fragment("selftest-physics-unit", unit_lit)
    assert not validate.errors and not validate.warnings, (validate.errors, validate.warnings)

    unit_split = mathmini.render(r"$\mathrm{m}\,\mathrm{s}^{-1}$")
    assert unit_split == '<span class="m"><span class="mop">m</span>\u2009<span class="mop">s</span><sup>-1</sup></span>', unit_split


def main() -> None:
    test_every_table_command()
    test_regressions()
    test_errors_and_unicode()
    test_validator_and_css()
    test_chemistry_smoke()
    test_physics_smoke()
    print("selftest_math: ALL PASSED")


if __name__ == "__main__":
    main()
