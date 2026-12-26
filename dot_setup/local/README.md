# Offline helper for the [full Dot setup](../full_setup.md)

This optional helper gives Dot a small set of commands for linked notes and two weekly checks. It runs locally on macOS and Linux with Python 3.10+ and an IANA time zone database. It has no network client, account access, scheduler or model integration. Dot handles language, decisions, source collection and delivery.

## Run the checks first

Read [kit.py](kit.py) and [test_kit.py](test_kit.py) at the same revision as the guide. From this directory run `python3 -I test_kit.py -v`. Tests run the real commands with disposable records. They never call a service.

To try the commands below, use a temporary workspace. For real installation follow [section 2 of the full setup](../full_setup.md#2-prepare-a-private-workspace). Keep all personal files outside the checkout and cloud sync.

```sh
umask 077
DEMO="$(mktemp -d)/demo"
python3 -I kit.py init "$DEMO"
cd "$DEMO"
python3 -I kit.py audit
```

`init` copies the helper and creates the managed folders and index. It does not install Dot instructions, register a vault or create jobs. Repeating it on the same version leaves the workspace untouched. It refuses to adopt a different directory or to initialize inside a normal Git checkout. Check sync and backup settings yourself. Use a private parent directory and one device as the writer.

## Try a decision, a correction and a withdrawal

The following data are fictional. Use the temporary workspace only. Run all workspace commands from its root.

```sh
python3 -I kit.py save <<'JSON'
{"id":"paper","area":"shared","kind":"decision","title":"Print proofs","aliases":["print proof","sample booklet"],"when":"Ordering a physical proof","text":"Choose matte paper unless a glossy finish is part of the test.","source":"Synthetic exercise","as_of":"2026-01-01","revision":0,"links":[]}
JSON
python3 -I kit.py route "Order a sample booklet"
python3 -I kit.py save <<'JSON'
{"id":"paper","area":"shared","kind":"decision","title":"Print proofs","aliases":["print proof","sample booklet"],"when":"Ordering a physical proof","text":"Choose recycled stock for a draft.","source":"Synthetic correction","as_of":"2026-01-02","revision":1,"links":[]}
JSON
python3 -I kit.py read paper
python3 -I kit.py retire paper 2
python3 -I kit.py route "Order a sample booklet"
python3 -I kit.py audit
```

Expect one match at first, the corrected rule at revision 2, then no matches and zero active notes. The original ID stays retired. Close the temporary session and discard only your test directory. Never import these exercises into a production vault.

## Command reference

| Command after `python3 -I kit.py` | Behavior |
| --- | --- |
| `save` | Read one complete JSON object from standard input. Supply revision 0 for a new ID or the current revision for a correction. Read back the receipt and test a different query. |
| `route "short intent" [--area ID]` | Search active titles and aliases using words and phrases. Returns applicable candidates with linked IDs in scope. Dot checks the conditions. Never put personal values in the intent. |
| `catalog [--area ID]` | List active IDs, titles and aliases. Use this for a paraphrase or to avoid a duplicate. |
| `read ID [--area ID]` | Read one active rule with its source. For edits omit the calculated fields `related` and `value_ready` from the object before calling `save`. |
| `put ID REVISION [--area ID]` | Store one non-secret line supplied on private standard input for a record with `needs_value` enabled. No value is printed. |
| `get ID REVISION [--area ID]` | Print the exact current value as JSON. Call only if local output can be handled privately. |
| `retire ID REVISION [--area ID]` | Withdraw one ID from active recall. Review incoming links and check for retained values. |
| `forget ID REVISION [--area ID]` | Only for an explicit deletion request. Permanently remove a note and its value from the live store. Verify ID and scope first. Resolve incoming links before deletion. |
| `audit` | Check the generated index, active links, expiry and value references across the vault. Inspect `ok` as well as the process exit code. |
| `window YYYY-MM-DD HH:MM Area/City` | Calculate a seven-calendar-day window from its scheduled end date. Inspect both local and UTC bounds. Ambiguous or nonexistent wall times need an explicit check. |
| `coverage` | Compare independent tracker ID lists from standard input. Inspect `sets_match`. This command cannot verify pagination or the provenance of the lists. |

IDs and area keys use lowercase ASCII letters, digits and hyphens, beginning with a letter. Reserve `index`. Use any language for titles, aliases and content. Store one plain line per field and use a list of IDs for `links`. A shared record can link to shared records. A topic can also link to records within that topic. Add a link from the more specific note to the general one. The reverse link appears in `related` for that topic. Area filters limit what the helper returns. All files remain readable by the operating system account.

Use `decision` for a confirmed standing choice, `fact` for verified information and `method` for a reusable procedure. Set `kind` to `candidate` for an uncertain suggestion. Inspect `Memory/review` privately. To confirm a candidate, submit the same ID, area and revision with verified content, source, date and active kind. To dismiss it, retire the ID. Keep sources short and free of private payloads. The tool cannot judge whether the text you give it is safe.

Optional fields are `expires` (first inactive date on the computer, `YYYY-MM-DD` or `null`) and `needs_value` (Boolean, default `false`). Resubmit the current revision on every update. Changes invalidate any previous value. To change only the value, first reverify and resave the rule, then use `put` with the new revision. If a stale value should be removed, verify and remove only the corresponding `Memory/values/ID.ref.md` under the owner's retention policy. Expiry and retirement stop retrieval. They do not erase data from disk, Obsidian caches or backups.

## Check a weekly collection

```sh
python3 -I kit.py window 2027-01-03 19:00 UTC
python3 -I kit.py coverage <<'JSON'
{"open":{"collected":["A"],"control":["A"]},"updated":{"collected":["B"],"control":["C"]}}
JSON
```

The end date belongs to ISO week `2026-W53`. Updated counts match but the IDs differ, so `sets_match` is false. Use `null` for an inaccessible or unfinished list. Use `[]` only for a complete empty list. A true result says only that the supplied sets agree. Check ordinary conversations separately.

## Working safely

The helper keeps plain Markdown on disk. It checks private file modes, locks its own writes, validates revisions and replaces each managed file atomically. A multi-file operation can still be interrupted. Keep Obsidian edits out of managed folders. The app does not share the writer lock. Use a separate folder for free-form notes. Do not mix in other vault templates or put credentials here.

For a failed check, stop writing, inspect the named record privately, compare it with a known good backup and repair only the affected files. A stale link can be removed by editing the referring rule through `save`. Test a restore in a fresh private directory and rerun `audit`. If a write result is uncertain, read the current revision before retrying. Never loosen access or delete the vault to pass a check.
