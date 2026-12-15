# The demo environment scripts

One directory per quickstart episode, two scripts each. They are the only source of the commands an
episode types, so the pinned comment, the clean take and the rough take all come from the same
place (`../../../plan/production.md`, "The demo environment").

- `reset.sh` puts this machine in the episode's starting state and nothing more. It says what it
  will do, asks for `yes` before anything destructive, refuses to touch a `~/demo` these scripts did
  not make (the marker is `~/demo/.ankka-demo`, written by Q2's first step), and is safe to run twice.
- `steps.sh` holds every command the episode runs, in beat order, each under a `# beat N:` comment
  that quotes the script's screen column. It is driven, not blasted: each step prints the command
  the way the recording terminal shows it (`❯ command`), waits for Enter, then runs it. A command
  that belongs in the other pane (`sbt run`, the console) is printed and waited for, not run.
  `STEPS_AUTO=1 ./steps.sh` skips every wait, for a dry run on a reset machine.
  Q2's script prints only commands: anything addressed to the person driving (what to look at,
  what to do in pane 1) is a cue, spoken by default so it never lands in the recording
  (`STEPS_CUE` in `beatlog.sh`; `STEPS_CUE=print` puts it back in the terminal).

## Before the Q1 take

Two Homebrew warnings come from this machine, not from ankka, and the recording shell cannot hide
them: a list of taps Homebrew does not trust (trust or untap them first, `brew trust <tap>` or
`brew untap <tap>`), and "A newer Command Line Tools release is available" (update them in
Software Update first). The "Tier 2 configuration" note appears on a macOS newer than Homebrew
supports and is cut in the edit.

## Using the pair

1. `reset.sh`, read what it says, answer `yes`.
2. Rough take: record, drive `steps.sh` step by step, talk over it.
3. Transcript to script (`production.md`, step 2).
4. `reset.sh` again, clean silent take, `steps.sh` again at the pace the script needs.
5. Before publishing: `reset.sh`, then `STEPS_AUTO=1 steps.sh` must get to the end; that is the
   checklist's "every command in the pinned comment was run from `steps.sh` on a reset machine".

Two panes: pane 1 runs the long-lived process (`sbt run`, `ankka local console`), pane 2 drives
`steps.sh`. The editor is `DEMO_EDITOR` (default `code`). Long steps run under `caffeinate -i`.

| Episode | Directory | Starts from | Destructive steps in `reset.sh` |
|---|---|---|---|
| Q1 | `q1/` | no `ankka` on the machine; Docker running; JDK 21 and sbt present | `brew uninstall ankka` |
| Q2 | `q2/` | `~/demo` empty; the CLI installed; no `orders_pgdata` volume | `docker compose down -v` in `~/demo/orders`; empties `~/demo` except `ankka/` and the marker |
| Q3 | `q3/` | Q2 finished: `orders` on `:9000` with `i1` written; no console on `:9889` | none; it starts Postgres and asks you to start `sbt run` if it is not answering |
| Q4 | `q4/` | Q3 finished, service stopped: the template committed and tagged `q4-start`, Postgres up with `i1` | `git reset --hard q4-start`; `docker compose down -v` and a re-seed of `i1` by running the service once; stopping whatever listens on `:9000`/`:9889` |
| Q5 | `q5/` | Q4 committed (`feat: rename an item`, tagged `q5-start`), clean; `claude` on PATH; `.mcp.json` trusted once by hand | `git reset --hard q5-start`; `docker compose down -v` and a re-seed of `i1` added and renamed; stopping `:9000` |
| Q6 | `q6/` | Q4 committed and clean; `~/demo/ankka` at `v0.20.0` (cloned if absent); no kind cluster `ankka`; `~/.ankka/config.json` and `credentials.json` moved to dated `.bak` files | `kind delete cluster --name ankka`; moving the two `~/.ankka` files aside (never deleted) |
| D1 | `d1/` | the CLI installed; `~/demo` empty; the local platform up and logged in, project `checkout` (`d1/platform.sh` stands it up off camera, with a kubeconfig of its own, `~/.kube/ankka-demo.config`); no `orders` service on it; nothing on `:9000`, `:5432`, `:9889` | `docker compose down -v` in `~/demo/orders`; empties `~/demo` except `ankka/` and the marker; `ankka services delete orders` |

Q4 to Q6 source `lib.sh` for `step`, `pane1`, `note`, `confirm`, `wait_for_port` and `require_marker`;
Q4's code changes are `q4/patches/*.diff`, regenerated from the template and the docs by
`q4/make-patches.py <ankka checkout>`, which also proves they apply to a fresh `ankka init orders`.
