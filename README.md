# Classical Extras Picard 3 migration

This project is in assessment and baseline preparation. It is **not a working Picard 3 plugin** and is not ready for installation or use on a music library.

The local, untracked `upstream-classical-extras/` directory holds an unmodified snapshot of Classical Extras 2.0.14 from the [upstream 2.0 branch](https://github.com/metabrainz/picard-plugins/tree/2.0/plugins/classical_extras), repository revision `efb04f6f9834a33573deb953ec3824f8bb828e15`. It is not included in this repository while license provenance is investigated. Obtain that exact directory from upstream to reproduce the local baseline. See its original notices and documentation.

The intended comparison targets are Picard `release-2.13.3` and `release-3.0.6`, subject to confirming their exact commits and building runnable environments. Neither has yet been run for this project. The initial assessment is in [FEASIBILITY.md](FEASIBILITY.md).

`option-inventory.json` records all 206 entries from the seven upstream option groups, including their original defaults and metadata. Rebuild it with `python3 tools/inventory_options.py > option-inventory.json`; this executes the frozen upstream constants module. It is an inventory, not proof of settings migration or behavior parity. The persisted options-page tab and other core settings are outside those groups and need separate migration analysis.

Before distributing the plugin source, verify the license provenance of `suffixtree.py`, which credits Ilya Stepanov and Mark Evens but has no explicit license grant in the file. The apparent [original code](https://gist.github.com/istepanov/6506508) also does not specify a license and includes an unanswered license question.
