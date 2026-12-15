# X10: Where every piece of state lives

Tier: explainer. Length: 6:00. Pairs with `docs/concepts/architecture.md`, "Where state lives",
`docs/build/personal-data.md` and `docs/platform/erasure.md`.
Seen in: Q2, Q3. Names next: the quickstart playlist.
Takeaway: every durable thing a service has is in one Postgres database that belongs to that
service; an instance's memory is a cache; two services never share a database. The one thing kept
elsewhere is the key to a person's data, so that destroying the key erases every copy.
Visuals: CD-01, CD-02, DG-11, DG-05, AN-02, CD-04.

## Beats

| # | Screen | Voice |
|---|---|---|
| 1 | SC-05 from Q2: ctrl-c, `sbt run`, the item still there | You saw this in episode two. Here is where it went. |
| 2 | CD-01 | |
| 3 | DG-11: the database box, empty | Every piece of durable state a service has is in one Postgres database that belongs to that service. |
| 4 | DG-11: the journal and snapshot tables | An event sourced entity's events and snapshots: the event journal. A workflow's step transitions: the same journal, because its events are its transitions. An agent's conversation: the same journal, as an entity's events. |
| 5 | DG-11: the durable state table | A key value entity's current value: the durable state table. |
| 6 | DG-11: the view tables, one per view | A view's rows: one table per view, each row as JSON, named after the component id. |
| 7 | DG-11: the offset tables | How far each projection has read: the offset tables. That is what lets a view be rebuilt by bumping its version, and what makes a consumer at-least-once. |
| 8 | DG-11: the timer table | Scheduled timers: the timer table, swept by one instance, each row naming a handler by its wire name. A recurring timer is the same row with no end. |
| 9 | DG-11: the greyed memory region beside the database; AN-02 | And memory. An instance holds entities in memory only as a cache. An idle entity is dropped after two minutes and rebuilt from the journal the next time it is called. Restarting or losing an instance loses nothing, which is what you watched. |
| 10 | DG-05: a trace's unattributed bar | The millisecond the entity took and the forty the request took: the difference was the journal write. The console calls it unattributed because it belongs to the platform, not to a component. |
| 11 | DG-11: two services, two databases, a red cross on a shared one | Each service has its own database, and two services must never share one. Views and timers are keyed by component id alone, and a service's timer sweeper deletes timers for components it does not know, so two services on one database delete each other's timers. The platform provisions a separate database per service for this reason; on a laptop, you do. |
| 12 | CD-02 "A person's data"; DG-11: a field in the journal drawn as ciphertext; the same field in a view table, on a topic, in a backup | One thing in that database is not readable from it. A field about a person is a personal field of a data subject, and every store holds it encrypted under that subject's key. |
| 13 | DG-11: the keyring, a box outside the service's database, with its own database | The keys are kept by the installation's keyring, apart from every project's database and every backup. |
| 14 | DG-11: one key struck out; every copy of the field greyed, the amounts and ids beside it unchanged | An erasure destroys the subject's key. Every copy, in every table, topic and backup, reads as erased. Nothing was rewritten. |
| 15 | a text card of the limits | It makes data unreadable; it deletes nothing. An entity in memory keeps what it decrypted until it leaves memory. It is off until an installation runs a keyring. |
| 16 | DG-11: the schema arrow from the runtime library | The schema comes out of the `ankka-runtime` library, so it always matches the runtime the service runs. Within a supported version range it is additive. Postgres applies it only to an empty volume, which is the one trap on a laptop. |
| 17 | CD-04: the quickstart playlist, Q2 | That is the last of the ten. To start from the beginning with your hands on it, the quickstart series begins with installing the tools; episode two is where this state was made. |

## Read-out

The words to say, beat by beat. Screen cues in brackets. About 800 words, 6 and a half minutes at the
reading pace in `plan/production.md`. Talk around it where the take needs it; the transcript of
what was actually said replaces this.

**1** [SC-05 from Q2: ctrl-c, sbt run, the item still there]
You saw this in episode two. The service stopped, started again, and the item was still there. Here is where it went.

**2** [title card]

**3** [DG-11: the database box, empty]
Every piece of durable state a service has is in one Postgres database that belongs to that service. Here is what goes in it.

**4** [DG-11: the journal and snapshot tables]
An event sourced entity's events and snapshots: the event journal and the snapshot tables. A workflow's step transitions: the same journal, because a workflow's events are its transitions. An agent's conversation: the same journal again, as an entity's events.

**5** [DG-11: the durable state table]
A key value entity's current value: the durable state table.

**6** [DG-11: the view tables, one per view]
A view's rows: one table per view, each row held as JSON.

**7** [DG-11: the offset tables]
How far each projection has read: the projection offset tables. A view or a consumer follows changes through a projection that records its position, which is why it sees every change at least once, and some time after it was stored.

**8** [DG-11: the timer table]
Scheduled timers: the timer table. One instance in the cluster sweeps it and makes the calls that are due.

**9** [DG-11: the greyed memory region beside the database; AN-02]
And memory. An instance holds entities in memory only as a cache. An entity that has received nothing for two minutes is dropped, and the next command rebuilds it from its snapshot and journal. Restarting or losing an instance loses nothing. That is what you watched in episode two.

**10** [DG-05: a trace's unattributed bar]
In the console's trace, the entity's handler took a moment and the request took longer. The difference is the journal write. The console calls that time unattributed: time inside a span that none of its children account for, such as a journal write, a model call or a database wait. It is often where the answer is.

**11** [DG-11: two services, two databases, a red cross on a shared one]
Each service has its own database, and two services must never share one. That is a correctness requirement, not a convention. The timer table has no service column, so each service's sweeper deletes rows whose component id it does not recognise. Two services on one database delete each other's timers. View tables and projection offsets are named from component ids alone and collide the same way. The platform provisions a separate database per service for this reason, and each database refuses connections from any other service's certificate. Keep the same rule on your own machine.

**12** [section card; DG-11: a field in the journal as ciphertext; the same field in a view table, on a topic, in a backup]
One thing in that database cannot be read from it alone. A service that keeps records about people keeps them in a journal it never rewrites, in snapshots, in view tables, on topics, and in the backups of all of those. When a person asks to be forgotten, those copies cannot be found and rewritten one by one, and a backup cannot be rewritten at all. So ankka encrypts instead of deleting. A field about a person is declared as a personal field of one data subject, and every store holds it encrypted under that data subject's key.

**13** [DG-11: the keyring, outside the service's database, with its own]
The keys are not in the service's database. They are kept by the installation's keyring, a platform program with its own database, apart from every project's database and every project's backup. That separation is the whole point. A project's backup holds only ciphertext.

**14** [DG-11: one key struck out; every copy of the field greyed, the amounts and ids unchanged]
An erasure destroys one data subject's key. From then on every copy of every personal field of that subject reads as erased: in the journal, in the snapshots, in the views, on the topics and in the backups. Nothing was rewritten. Everything that is not a personal field, an amount, an id, a time, reads as it was written, so a ledger still balances. Name a data subject by a kind and an id, never by a name or an email address, because the subject's name is in the clear everywhere.

**15** [a text card of the limits]
The limits, from the limitations page. An erasure makes data unreadable, and deletes nothing. An entity already in memory keeps what it decrypted until it is dropped or its instance restarts; views, consumers and every recovery read the subject as erased within sixty seconds. A backup of the keyring itself can still recover a key until that backup ages out. What has left the installation, a prompt sent to a model provider, an export, an email, is not reached. And erasure is off until an installation runs a keyring. On your own machine the local keyring keeps its keys in the service's database, which is for development only.

**16** [DG-11: the schema arrow from the runtime library]
The schema ships inside the ankka-runtime library, so it always matches the runtime the service runs. On the platform it is applied to the service's database before the first instance starts, and again every time an instance starts, which is safe to repeat. Within a supported range the schema only ever gains tables and columns, so a service on the older minor keeps running on a platform that has moved to the newer one. On a laptop there is one trap. Postgres applies its initialisation scripts only to an empty volume. After an upgrade, extract the schema again and recreate the volume, and know that this deletes local data.

**17** [end card: the quickstart playlist, Q2]
That is the last of the ten explainers. To start from the beginning with your hands on it, the quickstart series begins with installing the tools. Episode two is where this state was made.

## Cut points (shorts)
- S-41: beat 9, "an instance's memory is a cache; the journal is the truth", 30 s.
- S-42: beat 11, "never point two services at one database", 30 s.
- S-52: beats 12 to 14, "erase a person by destroying a key; nothing is rewritten, backups included", 40 s.

## Tangents
- Backups and recovery: `operate/recovery.md`, a platform episode later.
- Object storage buckets, which are state outside Postgres: `build/object-storage.md`.

## Pinned comment
Docs: concepts/architecture.md ("Where state lives"), platform/databases.md, build/personal-data.md, platform/erasure.md. Recorded with ankka 0.20.0.
