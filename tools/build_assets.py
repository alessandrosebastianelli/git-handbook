#!/usr/bin/env python3
"""Generates assets/*.svg (animated, SMIL) and assets/first-commit.gif (real git output).

Needs Pillow for the GIF. SVGs use no scripts and no external fonts, so they render inside
GitHub README files.
"""
import glob
import os
import pathlib
import shutil
import subprocess
import tempfile

ASSETS = pathlib.Path(__file__).resolve().parent.parent / "assets"
ASSETS.mkdir(exist_ok=True)

BLUE, GREEN, PURPLE, ORANGE, GREY, INK = "#0969da", "#1a7f37", "#8250df", "#bc4c00", "#57606a", "#1f2328"
FONT = "font-family=\"-apple-system,Segoe UI,Helvetica,Arial,sans-serif\""


# ------------------------------------------------------------------ helpers
def kt(values):
    return ";".join("%.4f" % v for v in values)


def window(t0, t1, T, fade=0.3):
    """opacity 0 -> 1 at t0, 1 -> 0 at t1, looping every T seconds."""
    a, b, c, d = t0 / T, (t0 + fade) / T, (t1 - fade) / T, t1 / T
    return ('<animate attributeName="opacity" dur="%ss" repeatCount="indefinite" '
            'values="0;0;1;1;0;0" keyTimes="%s"/>' % (T, kt([0, a, b, c, d, 1])))


def reveal(t0, T, fade=0.4):
    """opacity 0 until t0, then visible until the end of the loop (fades out just before it)."""
    return ('<animate attributeName="opacity" dur="%ss" repeatCount="indefinite" '
            'values="0;0;1;1;0;0" keyTimes="%s"/>' % (T, kt([0, t0 / T, (t0 + fade) / T, (T - 0.9) / T, (T - 0.3) / T, 1])))


def fly(points, T, color, r=9):
    """A circle that flies along [(t, x, y), ...] and is only visible between the first and last t."""
    t_first, t_last = points[0][0], points[-1][0]
    times = [0] + [p[0] / T for p in points] + [1]
    xs = [points[0][1]] + [p[1] for p in points] + [points[-1][1]]
    ys = [points[0][2]] + [p[2] for p in points] + [points[-1][2]]
    op = [0] + [1] * len(points) + [0]
    op[1], op[-2] = 1, 1
    # make the circle invisible outside [t_first, t_last]
    times_op = [0, max(t_first / T - 0.001, 0), t_first / T, t_last / T, min(t_last / T + 0.001, 1), 1]
    return (
        '<circle r="%d" fill="%s" cx="%s" cy="%s" opacity="0">'
        '<animate attributeName="cx" dur="%ss" repeatCount="indefinite" values="%s" keyTimes="%s"/>'
        '<animate attributeName="cy" dur="%ss" repeatCount="indefinite" values="%s" keyTimes="%s"/>'
        '<animate attributeName="opacity" dur="%ss" repeatCount="indefinite" values="0;0;1;1;0;0" keyTimes="%s"/>'
        '</circle>' % (r, color, xs[0], ys[0], T, ";".join(map(str, xs)), kt(times), T, ";".join(map(str, ys)), kt(times),
                       T, kt(times_op)))


def caption(text, t0, t1, T, x, y, size=17, color=INK, anchor="middle"):
    return ('<text x="%s" y="%s" text-anchor="%s" font-size="%d" font-weight="600" fill="%s" %s opacity="0">%s%s</text>'
            % (x, y, anchor, size, color, FONT, window(t0, t1, T), text))


def svg(w, h, body, defs="", title=""):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 %d %d" width="%d" height="%d" role="img" aria-label="%s">'
            '<title>%s</title><defs>%s<marker id="ah" markerWidth="10" markerHeight="8" refX="9" refY="4" orient="auto">'
            '<path d="M0,0 L10,4 L0,8 z" fill="%s"/></marker></defs>'
            '<rect x="1" y="1" width="%d" height="%d" rx="12" fill="#f6f8fa" stroke="#d0d7de"/>%s</svg>\n'
            % (w, h, w, h, title, title, defs, GREY, w - 2, h - 2, body))


def box(x, y, w, h, title, sub, hl=None, T=None):
    s = ('<rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="#ffffff" stroke="#8c959f" stroke-width="1.5"/>' % (x, y, w, h))
    s += '<text x="%s" y="%s" text-anchor="middle" font-size="16" font-weight="700" fill="%s" %s>%s</text>' % (x + w / 2, y + 34, INK, FONT, title)
    s += '<text x="%s" y="%s" text-anchor="middle" font-size="13" fill="%s" %s>%s</text>' % (x + w / 2, y + 56, GREY, FONT, sub)
    if hl:
        s += ('<rect x="%s" y="%s" width="%s" height="%s" rx="10" fill="none" stroke="%s" stroke-width="4" opacity="0">%s</rect>'
              % (x, y, w, h, BLUE, window(hl[0], hl[1], T, 0.25)))
    return s


# ------------------------------------------------------------------ 1. four places
def four_places():
    T = 14
    W, H = 900, 320
    xs = [30, 255, 480, 705]
    bw, by, bh = 150, 100, 80
    cx = [x + bw / 2 for x in xs]
    cy = by + bh / 2
    b = ""
    b += box(xs[0], by, bw, bh, "Working folder", "the files you edit", (0.5, 2.2), T)
    b += box(xs[1], by, bw, bh, "Staging area", "the waiting room", (2.3, 4.2), T)
    b += box(xs[2], by, bw, bh, "Local repository", "history on your PC", (4.4, 6.3), T)
    b += box(xs[3], by, bw, bh, "GitHub", "online copy (remote)", (6.5, 8.5), T)
    for i, label in enumerate(["git add", "git commit", "git push"]):
        x1, x2 = xs[i] + bw + 4, xs[i + 1] - 4
        b += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="2.5" marker-end="url(#ah)"/>' % (x1, cy, x2, cy, GREY)
        b += '<text x="%s" y="%s" text-anchor="middle" font-size="13" font-family="Consolas,Menlo,monospace" fill="%s">%s</text>' % ((x1 + x2) / 2, cy - 10, BLUE, label)
    back = "M %s %s C %s 270, %s 270, %s %s" % (cx[3], by + bh + 4, cx[3], cx[0], cx[0], by + bh + 4)
    b += '<path id="back" d="%s" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="6 5" marker-end="url(#ah)"/>' % (back, GREY)
    b += '<text x="%s" y="296" text-anchor="middle" font-size="13" font-family="Consolas,Menlo,monospace" fill="%s">git pull  (git clone the first time)</text>' % (W / 2, ORANGE)
    # moving dot 1: a change travelling up
    dy = by + bh - 14
    b += fly([(0.5, cx[0], dy), (1.6, cx[0], dy), (2.4, cx[1], dy), (4.0, cx[1], dy), (4.7, cx[2], dy),
              (6.0, cx[2], dy), (6.7, cx[3], dy), (8.4, cx[3], dy)], T, BLUE, r=8)
    # moving dot 2: colleagues' work coming back along the dashed path
    t0, t1 = 9.2, 12.8
    b += ('<circle r="9" fill="%s" opacity="0"><animateMotion dur="%ss" repeatCount="indefinite" calcMode="linear" '
          'keyPoints="0;0;1;1" keyTimes="%s"><mpath href="#back"/></animateMotion>%s</circle>'
          % (ORANGE, T, kt([0, t0 / T, t1 / T, 1]), window(t0, t1 + 0.3, T, 0.2)))
    caps = [("1. You create or edit a file", 0.5, 2.2), ("2. git add: it waits in the staging area", 2.3, 4.2),
            ("3. git commit: a snapshot is saved in your local history", 4.4, 6.3),
            ("4. git push: the commit reaches GitHub", 6.5, 8.5),
            ("5. git pull: your colleagues' work comes back to you", 9.2, 13.0)]
    for text, a, c in caps:
        b += caption(text, a, c, T, W / 2, 55, 18)
    b += '<text x="%s" y="28" text-anchor="middle" font-size="13" fill="%s" %s>The four places a file travels through</text>' % (W / 2, GREY, FONT)
    return svg(W, H, b, title="The four places in Git: working folder, staging area, local repository, GitHub")


# ------------------------------------------------------------------ 2. branch and merge
def branch_and_merge():
    T = 16
    W, H = 900, 300
    my, fy = 110, 205
    A, B, D, M = 110, 230, 440, 640
    C1, C2 = 330, 520
    b = '<text x="%s" y="28" text-anchor="middle" font-size="13" fill="%s" %s>A branch is a parallel line of work</text>' % (W / 2, GREY, FONT)
    b += '<text x="40" y="%s" font-size="14" font-weight="700" fill="%s" %s>main</text>' % (my + 5, BLUE, FONT)

    def g(t0, inner):
        return '<g opacity="0">%s%s</g>' % (reveal(t0, T), inner)

    def line(x1, y1, x2, y2, c):
        return '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (x1, y1, x2, y2, c)

    def curve(x1, y1, x2, y2, c):
        mx = (x1 + x2) / 2
        return '<path d="M %s %s C %s %s, %s %s, %s %s" fill="none" stroke="%s" stroke-width="4" stroke-linecap="round"/>' % (x1, y1, mx, y1, mx, y2, x2, y2, c)

    def dot(x, y, c, label):
        return ('<circle cx="%s" cy="%s" r="13" fill="%s" stroke="#ffffff" stroke-width="3"/>'
                '<text x="%s" y="%s" text-anchor="middle" font-size="12" fill="%s" %s>%s</text>' % (x, y, c, x, y + 34 if y > 150 else y - 22, GREY, FONT, label))

    b += g(0.5, line(A, my, B, my, BLUE) + dot(A, my, BLUE, "commit A") + dot(B, my, BLUE, "commit B"))
    b += g(3.6, curve(B, my, C1, fy, GREEN) + dot(C1, fy, GREEN, "commit C") +
           '<text x="%s" y="%s" text-anchor="middle" font-size="14" font-weight="700" fill="%s" %s>feature</text>' % ((C1 + C2) / 2, fy - 14, GREEN, FONT))
    b += g(6.2, line(C1, fy, C2, fy, GREEN) + dot(C2, fy, GREEN, "commit D"))
    b += g(8.4, line(B, my, D, my, BLUE) + dot(D, my, BLUE, "commit E (colleague)"))
    b += g(10.8, line(D, my, M, my, BLUE) + curve(C2, fy, M, my, GREEN) + dot(M, my, PURPLE, "merge commit"))
    caps = [("1. You are on main: it has two commits", 0.5, 3.6),
            ("2. git switch -c feature: a new line of work starts", 3.6, 6.2),
            ("3. You commit on the branch: main is not touched", 6.2, 8.4),
            ("4. Meanwhile a colleague adds a commit to main", 8.4, 10.8),
            ("5. git merge feature: the two lines are joined", 10.8, 15.0)]
    for text, a, c in caps:
        b += caption(text, a, c, T, W / 2, 270, 18)
    return svg(W, H, b, title="Animated: a branch is created, receives commits and is merged back into main")


# ------------------------------------------------------------------ 3. two colleagues
def two_colleagues():
    T = 18
    W, H = 900, 330
    xs = [40, 370, 700]
    bw, by, bh = 160, 90, 120
    cx = [x + bw / 2 for x in xs]
    b = '<text x="%s" y="28" text-anchor="middle" font-size="13" fill="%s" %s>Two colleagues, one shared repository</text>' % (W / 2, GREY, FONT)
    for x, title, sub in [(xs[0], "Alice", "her computer"), (xs[1], "GitHub", "shared repository"), (xs[2], "Bob", "his computer")]:
        b += box(x, by, bw, bh, title, sub)
    for x1, x2 in [(xs[0] + bw + 4, xs[1] - 4), (xs[1] + bw + 4, xs[2] - 4)]:
        b += '<line x1="%s" y1="%s" x2="%s" y2="%s" stroke="#d0d7de" stroke-width="3" stroke-dasharray="4 4"/>' % (x1, by + 40, x2, by + 40)
    b += '<text x="%s" y="%s" text-anchor="middle" font-size="13" font-family="Consolas,Menlo,monospace" fill="%s">git push / git pull</text>' % ((xs[0] + bw + xs[1]) / 2, by + 30, GREY)
    b += '<text x="%s" y="%s" text-anchor="middle" font-size="13" font-family="Consolas,Menlo,monospace" fill="%s">git push / git pull</text>' % ((xs[1] + bw + xs[2]) / 2, by + 30, GREY)
    sy = by + 92  # commits stored inside boxes
    slot = {"blue": -22, "orange": 22}

    def stored(i, color, c, t0):
        return '<circle cx="%s" cy="%s" r="11" fill="%s" stroke="#fff" stroke-width="2" opacity="0">%s</circle>' % (cx[i] + slot[color], sy, c, reveal(t0, T))

    b += stored(0, "blue", BLUE, 0.6) + stored(1, "blue", BLUE, 5.6) + stored(2, "blue", BLUE, 10.6)
    b += stored(2, "orange", ORANGE, 11.6) + stored(1, "orange", ORANGE, 15.0) + stored(0, "orange", ORANGE, 16.6)
    y = by + 42
    b += fly([(3.0, cx[0] + 80, y), (5.6, cx[1] - 80, y)], T, BLUE)
    b += fly([(8.6, cx[1] + 80, y), (10.6, cx[2] - 80, y)], T, BLUE)
    b += fly([(13.4, cx[2] - 80, y), (15.0, cx[1] + 80, y)], T, ORANGE)
    b += fly([(15.0, cx[1] - 80, y), (16.6, cx[0] + 80, y)], T, ORANGE)
    caps = [("1. Alice commits on her computer", 0.6, 3.0), ("2. git push: her commit travels to GitHub", 3.0, 5.6),
            ("3. GitHub has it. Bob's copy is behind", 5.6, 8.6), ("4. Bob runs git pull: the commit arrives on his computer", 8.6, 11.4),
            ("5. Bob commits his own work", 11.4, 13.4), ("6. Bob pushes, Alice pulls: everyone has everything", 13.4, 17.4)]
    for text, a, c in caps:
        b += caption(text, a, c, T, W / 2, 275, 18)
    return svg(W, H, b, title="Animated: Alice pushes a commit, Bob pulls it, Bob pushes his own, Alice pulls")


# ------------------------------------------------------------------ 4. terminal GIF from real output
def terminal_gif():
    from PIL import Image, ImageDraw, ImageFont
    tmp = tempfile.mkdtemp(prefix="gifdemo_")
    home = pathlib.Path(tmp) / "home" / "you"
    proj = home / "my-first-repo"
    proj.mkdir(parents=True)
    env = {"PATH": os.environ["PATH"], "HOME": str(home), "GIT_CONFIG_NOSYSTEM": "1", "LC_ALL": "C.UTF-8"}
    for k, v in [("user.name", "Anna Rossi"), ("user.email", "anna@example.org"), ("init.defaultBranch", "main")]:
        subprocess.run(["git", "config", "--global", k, v], env=env, check=True)
    cmds = ['git init', 'echo "# My notes" > notes.md', 'git status --short', 'git add notes.md',
            'git commit -m "Add first notes"', 'git log --oneline']
    transcript = []
    for c in cmds:
        r = subprocess.run(["bash", "-c", c], cwd=proj, env=env, capture_output=True, text=True)
        out = (r.stdout + r.stderr).replace(str(home), "/home/you").rstrip("\n")
        transcript.append((c, out.splitlines() if out else []))
    shutil.rmtree(tmp, ignore_errors=True)

    mono = next(iter(glob.glob("/usr/share/fonts/**/DejaVuSansMono.ttf", recursive=True)), None)
    font = ImageFont.truetype(mono, 15) if mono else ImageFont.load_default()
    W, H, LH, top = 780, 400, 21, 46
    maxlines = (H - top - 12) // LH
    bg, fg, green, dim = (13, 17, 23), (230, 237, 243), (63, 185, 80), (139, 148, 158)

    def frame(lines, cursor=True):
        im = Image.new("RGB", (W, H), bg)
        d = ImageDraw.Draw(im)
        d.rectangle([0, 0, W, 32], fill=(22, 27, 34))
        for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]):
            d.ellipse([14 + i * 22, 10, 26 + i * 22, 22], fill=c)
        d.text((W / 2, 16), "Terminal: ~/my-first-repo", font=font, fill=dim, anchor="mm")
        for i, (kind, text) in enumerate(lines[-maxlines:]):
            y = top + i * LH
            if kind == "cmd":
                d.text((16, y), "$", font=font, fill=green)
                d.text((38, y), text + ("█" if cursor and i == len(lines[-maxlines:]) - 1 else ""), font=font, fill=fg)
            else:
                d.text((38, y), text, font=font, fill=dim if text.startswith("hint") else fg)
        return im

    frames, durs = [], []
    shown = []
    for cmd, out in transcript:
        shown.append(("cmd", ""))
        for n in range(0, len(cmd) + 1, 3):
            shown[-1] = ("cmd", cmd[:n])
            frames.append(frame(shown)); durs.append(60)
        shown[-1] = ("cmd", cmd)
        frames.append(frame(shown)); durs.append(450)
        for line in out:
            shown.append(("out", line))
        frames.append(frame(shown, cursor=False)); durs.append(1100)
    shown.append(("cmd", ""))
    frames.append(frame(shown)); durs.append(2500)
    pal = [f.convert("P", palette=Image.ADAPTIVE, colors=32) for f in frames]
    pal[0].save(ASSETS / "first-commit.gif", save_all=True, append_images=pal[1:], duration=durs, loop=0, optimize=True)
    return transcript


if __name__ == "__main__":
    (ASSETS / "four-places.svg").write_text(four_places(), encoding="utf-8")
    (ASSETS / "branch-and-merge.svg").write_text(branch_and_merge(), encoding="utf-8")
    (ASSETS / "two-colleagues.svg").write_text(two_colleagues(), encoding="utf-8")
    t = terminal_gif()
    print("assets written to", ASSETS)
    for c, o in t:
        print("$", c); [print("  ", l) for l in o]
