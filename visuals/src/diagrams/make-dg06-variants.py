#!/usr/bin/env python3
"""Generate the per-language DG-06 variants from the Scala source's skeleton.

Each variant: the same style block, defs, background and title block as DG-06.svg; a tree of
(depth, name, amber?) lines; brackets over line ranges; the closing caption naming the file that
registers components. Tree lines are `step` px apart from y 400; depth d names start at x 1060 + 120 d.
"""
import re, sys
from pathlib import Path

SRC = Path.home() / "Documents/ankka-videos/visuals/src/diagrams/DG-06.svg"
OUT = SRC.parent
skel = SRC.read_text()
head = skel[: skel.index("  <!-- title, in the left margin -->")]
CH = 28.8  # JetBrains Mono advance at 48 px

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")

def build(name, lang, desc, sub1, sub2, step, tree, brackets, caption_file, caption_y):
    ys = [400 + i * step for i in range(len(tree))]
    out = [head.replace('<title id="t">The shape of a service</title>', f'<title id="t">The shape of a service, {lang}</title>')]
    out[0] = re.sub(r'<desc id="d">.*?</desc>', f'<desc id="d">{esc(desc)}</desc>', out[0], flags=re.S)
    out.append('  <!-- title, in the left margin -->\n')
    out.append('  <text class="sans title" x="160" y="300" dominant-baseline="auto">The shape of a service</text>\n')
    out.append(f'  <text class="sans subtitle" x="160" y="380" dominant-baseline="auto">{esc(sub1)}</text>\n')
    out.append(f'  <text class="sans subtitle" x="160" y="440" dominant-baseline="auto">{esc(sub2)}</text>\n\n')
    out.append(f'  <!-- the square core: x 1020..2820, y 180..1980; tree lines {step} px apart from y 400; depth d names start at x 1060 + 120 d -->\n')
    # guides
    out.append('  <g id="guides">\n')
    for i, (d, nm, _) in enumerate(tree):
        children = []
        for j in range(i + 1, len(tree)):
            dj = tree[j][0]
            if dj <= d:
                break
            if dj == d + 1:
                children.append(j)
        if not children:
            continue
        vx = 1060 + 120 * d + 20
        out.append(f'    <path class="guide" d="M{vx} {ys[i] + 40} L{vx} {ys[children[-1]]}"/>\n')
        out.append('    <path class="guide" d="' + " ".join(f"M{vx} {ys[c]} L{vx + 80} {ys[c]}" for c in children) + '"/>\n')
    out.append('  </g>\n\n')
    # tree
    out.append('  <g id="tree" class="mono code">\n')
    note = None
    for i, (d, nm, amber) in enumerate(tree):
        x = 1060 + 120 * d
        cls = ' class="amber"' if amber else ''
        out.append(f'    <text x="{x}" y="{ys[i]}"{cls}>{esc(nm)}</text>\n')
        if amber:
            note = (int(x + CH * len(nm) + 80), ys[i])
    out.append('  </g>\n')
    out.append(f'  <text class="sans note" x="{note[0]}" y="{note[1]}">what is registered</text>\n\n')
    # brackets
    for bid, a, b, label, sub in brackets:
        top, bot = ys[a] - 30, ys[b] + 30
        mid = (top + bot) // 2
        out.append(f'  <g id="bracket-{bid}">\n')
        out.append(f'    <path class="bracket" d="M2190 {top} L2210 {top} L2210 {bot} L2190 {bot} M2210 {mid} L2234 {mid}"/>\n')
        out.append(f'    <text class="sans label" x="2250" y="{mid - 24}">{esc(label)}</text>\n')
        out.append(f'    <text class="sans sub" x="2250" y="{mid + 28}">{esc(sub)}</text>\n')
        out.append('  </g>\n')
    out.append('\n  <!-- closing caption -->\n')
    out.append(f'  <text class="sans note" x="1920" y="{caption_y}" text-anchor="middle">{esc(caption_file)} registers every component;</text>\n')
    out.append(f'  <text class="sans note" x="1920" y="{caption_y + 65}" text-anchor="middle">one you forget fails at startup, not at its first request</text>\n')
    out.append('</svg>\n')
    (OUT / f"DG-06-{name}.svg").write_text("".join(out))
    print("wrote", OUT / f"DG-06-{name}.svg")

build("python", "Python",
      "The tree of the cart project the Python quickstart builds by hand with uv: pyproject.toml; cart.py, the domain and the entity in one file; api.py, the HTTP routes; main.py, which registers both; test_cart.py and test_integration.py, the two levels of test.",
      "the page's tree, built by hand,", "in Python", 130,
      [(0, "cart/", False), (1, "pyproject.toml", False), (1, "cart.py", False), (1, "api.py", False),
       (1, "main.py", True), (1, "test_cart.py", False), (1, "test_integration.py", False)],
      [("domain", 2, 2, "domain, entity", "data, events, handlers"),
       ("api", 3, 3, "api", "the HTTP routes"),
       ("test", 5, 6, "test", "two levels of proof")],
      "main.py", 1800)

build("typescript", "TypeScript",
      "The tree of the cart project the TypeScript quickstart builds by hand with npm: package.json, tsconfig.json; cart.ts, the shapes and the entity in one file; api.ts, the HTTP routes; main.ts, which registers both; cart.test.ts, both levels of test in one file.",
      "the page's tree, built by hand,", "in TypeScript", 130,
      [(0, "cart/", False), (1, "package.json", False), (1, "tsconfig.json", False), (1, "cart.ts", False),
       (1, "api.ts", False), (1, "main.ts", True), (1, "cart.test.ts", False)],
      [("domain", 3, 3, "domain, entity", "shapes, events, handlers"),
       ("api", 4, 4, "api", "the HTTP routes"),
       ("test", 6, 6, "test", "two levels, one file")],
      "main.ts", 1800)

build("rust", "Rust",
      "The tree of the cart crate the Rust quickstart builds by hand with cargo: Cargo.toml and .cargo/config.toml; under src, domain.rs with serde types only, entity.rs, endpoint.rs and lib.rs, which registers them and emits the module's exports; under tests, cart.rs with the unit, endpoint and integration tests.",
      "the page's tree, built by hand,", "in Rust", 110,
      [(0, "cart/", False), (1, "Cargo.toml", False), (1, ".cargo/config.toml", False), (1, "src/", False),
       (2, "domain.rs", False), (2, "entity.rs", False), (2, "endpoint.rs", False), (2, "lib.rs", True),
       (1, "tests/", False), (2, "cart.rs", False)],
      [("domain", 4, 4, "domain", "serde types only"),
       ("application", 5, 5, "application", "the entity"),
       ("api", 6, 6, "api", "the HTTP routes"),
       ("test", 9, 9, "test", "three tests, one file")],
      "lib.rs", 1800)

build("java", "Java",
      "The tree of the cart project ankka init writes for Java: pom.xml, service.json; under src/main/java, Main.java registers everything, LineItem.java, Cart.java and CartEvent.java are the domain, ShoppingCart.java the entity, CartEndpoint.java the HTTP routes; under src/test/java, ShoppingCartTest.java and ServiceTest.java, the two levels of test.",
      "the template's tree,", "in Java", 100,
      [(0, "cart/", False), (1, "pom.xml", False), (1, "service.json", False),
       (1, "src/", False), (2, "main/java/<package>/", False), (3, "Main.java", True), (3, "LineItem.java", False),
       (3, "Cart.java", False), (3, "CartEvent.java", False), (3, "ShoppingCart.java", False),
       (3, "CartEndpoint.java", False), (2, "test/java/<package>/", False), (3, "ShoppingCartTest.java", False),
       (3, "ServiceTest.java", False)],
      [("domain", 6, 8, "domain", "records and events"),
       ("application", 9, 9, "application", "the entity"),
       ("api", 10, 10, "api", "the HTTP routes"),
       ("test", 12, 13, "test", "two levels of proof")],
      "Main.java", 1850)

build("kotlin", "Kotlin",
      "The tree of the cart project ankka init writes for Kotlin: build.gradle.kts, gradle.properties, service.json; under src/main/kotlin, Main.kt registers everything, ShoppingCart.kt holds the domain and the entity, CartView.kt a view of every cart, CartEndpoint.kt the HTTP routes; under src/test/kotlin, ShoppingCartTest.kt, CartViewTest.kt and ServiceTest.kt, the two levels of test.",
      "the template's tree,", "in Kotlin", 100,
      [(0, "cart/", False), (1, "build.gradle.kts", False), (1, "gradle.properties", False),
       (1, "service.json", False), (1, "src/", False), (2, "main/kotlin/<package>/", False), (3, "Main.kt", True),
       (3, "ShoppingCart.kt", False), (3, "CartView.kt", False), (3, "CartEndpoint.kt", False),
       (2, "test/kotlin/<package>/", False), (3, "ShoppingCartTest.kt", False), (3, "CartViewTest.kt", False),
       (3, "ServiceTest.kt", False)],
      [("domain", 7, 7, "domain, entity", "data, events, handlers"),
       ("view", 8, 8, "view", "a table of every cart"),
       ("api", 9, 9, "api", "the HTTP routes"),
       ("test", 11, 13, "test", "two levels of proof")],
      "Main.kt", 1850)
