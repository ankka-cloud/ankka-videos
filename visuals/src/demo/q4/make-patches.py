#!/usr/bin/env python3
"""Regenerate q4/patches/ from the ankka Scala template and the docs' "Change the domain" section.

    python3 make-patches.py <path to the ankka checkout>

The "before" of each patch is the template file as `ankka init orders` renders it (package
`com.example.orders`, giter8's `\\$` unescaped). The "after" is that file with the edits the docs page
`get-started/first-service-scala.md` makes under "Change the domain". Run this again whenever the
template or that section changes, and check that the patches still apply to a fresh `ankka init orders`.
"""
import pathlib, subprocess, sys, tempfile

if len(sys.argv) != 2:
    sys.exit("usage: make-patches.py <ankka checkout>")
ankka = pathlib.Path(sys.argv[1]).expanduser()
g8 = ankka / "ankka.g8/src/main/g8"
here = pathlib.Path(__file__).resolve().parent
patches = here / "patches"
patches.mkdir(exist_ok=True)

PKG = "com.example.orders"
PKG_DIR = PKG.replace(".", "/")


def render(rel: str) -> str:
    text = (g8 / rel.replace(PKG_DIR, "$package$")).read_text()
    return text.replace("$package$", PKG).replace("\\$", "$")


def edit(text: str, old: str, new: str) -> str:
    if text.count(old) != 1:
        sys.exit(f"expected exactly one occurrence of:\n{old}")
    return text.replace(old, new)


files = {}

# 1 domain: a new event and the rule for applying it
rel = f"src/main/scala/{PKG_DIR}/domain/Item.scala"
t = render(rel)
t = edit(t,
         "    copy(name = name, count = this.count + count)\n",
         "    copy(name = name, count = this.count + count)\n\n"
         "  def onRenamed(name: String): Item = copy(name = name)\n")
t = edit(t,
         "  case ItemAdded(name: String, count: Int)\n",
         "  case ItemAdded(name: String, count: Int)\n  case Renamed(name: String)\n")
files["1-domain-Item.scala"] = (rel, t)

# 2 entity: apply the event, the handler, the request body, its serializer, the wire name
rel = f"src/main/scala/{PKG_DIR}/application/ItemEntity.scala"
t = render(rel)
t = edit(t,
         "    case ItemAdded(name, count) => currentState.onAdded(name, count)\n",
         "    case ItemAdded(name, count) => currentState.onAdded(name, count)\n"
         "    case Renamed(name)          => currentState.onRenamed(name)\n")
t = edit(t,
         "  /** A query: a `ReadOnlyEffect` cannot persist, and the compiler holds you to it. */\n",
         "  def rename(request: Rename): Effect[Done] =\n"
         "    if request.name.isBlank then effects.error(\"name must not be blank\")\n"
         "    else effects.persist(Renamed(request.name)).thenReply(_ => Done)\n\n"
         "  /** A query: a `ReadOnlyEffect` cannot persist, and the compiler holds you to it. */\n")
t = edit(t,
         "final case class AddItem(name: String, count: Int)\n",
         "final case class AddItem(name: String, count: Int)\n\n"
         "/** The request body of `rename`. */\n"
         "final case class Rename(name: String)\n")
t = edit(t,
         "  given Serializer[AddItem] = Codecs.serializer[AddItem](\"add-item\")\n",
         "  given Serializer[AddItem] = Codecs.serializer[AddItem](\"add-item\")\n"
         "  given Serializer[Rename]  = Codecs.serializer[Rename](\"rename\")\n")
t = edit(t,
         "  val addItem = command(\"add-item\")(_.addItem)\n",
         "  val addItem = command(\"add-item\")(_.addItem)\n"
         "  val rename  = command(\"rename\")(_.rename)\n")
files["2-application-ItemEntity.scala"] = (rel, t)

# 3 view: keep the row in step (the match over ItemEvent is no longer exhaustive without it)
rel = f"src/main/scala/{PKG_DIR}/application/ItemRows.scala"
t = render(rel)
t = edit(t,
         "        effects.updateRow(current.copy(name = name, count = current.count + count))\n",
         "        effects.updateRow(current.copy(name = name, count = current.count + count))\n"
         "      case Renamed(name) =>\n"
         "        effects.updateRow(current.copy(name = name))\n")
files["3-application-ItemRows.scala"] = (rel, t)

# 4 route: import, codec, route
rel = f"src/main/scala/{PKG_DIR}/api/ItemEndpoint.scala"
t = render(rel)
t = edit(t,
         f"import {PKG}.application.{{AddItem, ItemEntity, ItemRow, ItemRows}}\n",
         f"import {PKG}.application.{{AddItem, ItemEntity, ItemRow, ItemRows, Rename}}\n")
t = edit(t,
         "  private given JsonValueCodec[AddItem] = Codecs.make[AddItem]\n",
         "  private given JsonValueCodec[AddItem] = Codecs.make[AddItem]\n"
         "  private given JsonValueCodec[Rename]  = Codecs.make[Rename]\n")
t = edit(t,
         "  private def item(id: String) = client.forEventSourcedEntity(EntityId(id))\n",
         "  postBody(\"/{id}/name\") { (id: String, request: Rename) =>\n"
         "    item(id).call(ItemEntity.rename).invoke(request)\n"
         "  }\n\n"
         "  private def item(id: String) = client.forEventSourcedEntity(EntityId(id))\n")
files["4-api-ItemEndpoint.scala"] = (rel, t)

# 5 test: the entity-level case
rel = f"src/test/scala/{PKG_DIR}/ItemEntitySuite.scala"
t = render(rel)
t = edit(t,
         f"import {PKG}.application.{{AddItem, ItemEntity}}\n",
         f"import {PKG}.application.{{AddItem, ItemEntity, Rename}}\n")
t = edit(t,
         "  test(\"a query answers without changing anything\") {\n",
         "  test(\"renaming records the new name\") {\n"
         "    val kit    = newKit\n"
         "    val _      = kit.call(ItemEntity.addItem)(AddItem(\"Widget\", 1))\n"
         "    val result = kit.call(ItemEntity.rename)(Rename(\"Sprocket\"))\n"
         "    assertEquals(result.events, Vector(Renamed(\"Sprocket\")))\n"
         "    assertEquals(kit.currentState.name, \"Sprocket\")\n"
         "  }\n\n"
         "  test(\"a query answers without changing anything\") {\n")
files["5-test-ItemEntitySuite.scala"] = (rel, t)

with tempfile.TemporaryDirectory() as tmp:
    tmp = pathlib.Path(tmp)
    for name, (rel, after) in files.items():
        a = tmp / "a" / rel
        b = tmp / "b" / rel
        a.parent.mkdir(parents=True, exist_ok=True)
        b.parent.mkdir(parents=True, exist_ok=True)
        a.write_text(render(rel))
        b.write_text(after)
        diff = subprocess.run(
            ["git", "diff", "--no-index", f"a/{rel}", f"b/{rel}"],
            cwd=tmp, capture_output=True, text=True)
        if diff.returncode != 1:
            sys.exit(f"git diff produced nothing for {rel}: {diff.stderr}")
        # the headers come out as a/a/<rel> and b/b/<rel>; make them the project's own paths
        text = (diff.stdout
                .replace(f"a/a/{rel}", f"a/{rel}").replace(f"b/b/{rel}", f"b/{rel}"))
        (patches / f"{name}.diff").write_text(text)
        print(f"wrote patches/{name}.diff")
    # prove every patch applies to the rendered template
    subprocess.run(["git", "init", "-q"], cwd=tmp / "a", check=True)
    for name in files:
        subprocess.run(["git", "apply", "--check", str(patches / f"{name}.diff")],
                       cwd=tmp / "a", check=True)
    print("every patch applies to a fresh `ankka init orders`")
