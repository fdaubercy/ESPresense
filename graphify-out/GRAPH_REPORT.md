# Graph Report - ESPresense-1  (2026-12-14)

## Corpus Check
- cluster-only mode — file stats not available

## Summary
- 3178 nodes · 5922 edges · 194 communities (167 shown, 27 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 584 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `3d47e4fb`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- test_ksensor.cpp
- AdaptivePercentileRSSI
- Découverte MQTT et horodatage
- Empreintes BLE
- main/globals.h
- BleFingerprintCollection.cpp
- Serveur HTTP du module
- UI palette de commandes
- CI build de l'UI
- Pile BLE NimBLE
- CI build firmware
- UI dépendances de build
- Conception du squelette du fork ESPresense
- Réglages SPIFFS et GPIO
- Bus I2C
- UI coquille Svelte
- PowerMonitor.cpp
- HIL CrowCI
- SerialImprov.cpp
- module.py
- BleFingerprint.h
- Écran
- Tests AHTX0
- Batterie et ADC
- CI Claude
- UI enrôlement
- test_migration.cpp
- Capteur SCD30
- index_plans.mjs
- HIL verbeux
- CI lien alpha des PR
- LEDs
- Sorties et logique de sortie
- Release drafter
- CI revue Claude
- UI stores et thème
- +page.svelte
- URL MQTT et rapports
- release-drafter.yml
- defaults.h
- Settings.cpp
- test_settings_template.cpp
- Ble.h
- LEDs.cpp
- cpp.ts
- flawfinder-analysis.yml
- Addressable.h
- check_stack_allocations.py
- Network.cpp
- ui-tests.yml
- millis
- test_ibeacon.cpp
- JSON HTTP et capteur AHTX0
- cstdint
- ha-discovery.yml
- find.ts
- TemplateImport.svelte
- main/Settings.h
- CMakeLists.txt
- rssi.h
- ast-grep.yml
- auto-assign.yml
- AHTX0.cpp
- test_heap_watchdog.cpp
- wifi-network.spec.ts
- SensirionSCD4x.cpp
- main.cpp
- pr-labeler.yml
- pr-labeler.yml
- stack-usage.yml
- Inputs.cpp
- README.md
- pathlib
- DataTable.svelte
- parseBleSensorServiceData
- RSSI_CALIBRATION.md
- 2026-12-13-squelette-depot-design.md
- DS18B20Sensor.cpp
- dispatch.yml
- ui-build-cleanup.yml
- Secrets et commits du fork
- NTP.cpp
- SinglePWM.h
- Ble.h
- memory.md
- dependabot.yml
- test_tele_json.cpp
- outil-module.md
- AGENTS.md
- benchmark_rssi.py
- BUILDING.md
- parseBleSensorManufacturerData
- +page.svelte
- BUILDING.md
- unguarded-xsemaphoretake.yml
- REPRISES_DEPOTS_VOISINS.md
- unity
- REPRISES_DEPOTS_VOISINS.md
- README.md
- test_cse7766.cpp
- test_scan.py
- package.json
- bug_report.yml
- Réglages SPIFFS et GPIO
- sauvegarde.py
- BME280.cpp
- BMP180.cpp
- BMP280.cpp
- parseTeltonikaEye
- PinSelect.svelte
- feature_request.yml
- masquer
- Ble.cpp
- Cenv
- Settings.cpp
- Entrées GPIO et boutons
- Plan socle-depot : socle du fork ESPresense
- Communauté 119
- LED.h
- Network.cpp
- test_native_ble_axis_disabled/test_main.cpp
- SensirionSGP30.cpp
- SettingsTemplate.h
- package.json
- _FORMAT.md
- device-enrollment.spec.ts
- improv.py
- scan.py
- docs-screenshots.js
- auto_assign.yml
- stale.yml
- BTHome.h
- idf_component.yml
- Mise à jour HTTPS OTA
- Network.cpp
- PLATFORM_ROADMAP.md
- tsconfig.json
- hardware.spec.ts
- adaptive_reporting_plan.md
- parseur-plan.mjs
- vector
- commande_build
- parseGoveeH5105
- command-palette.spec.ts
- test_rssi_filter.cpp
- Network.cpp
- FUNDING.yml
- CMakeLists.txt
- flasher_url
- BleFingerprint.h
- agent.sh
- build.sh
- flash.sh
- Network.cpp
- util.h
- unity_stubs.c
- +layout.ts
- index_plans_edition.sh
- rappel_apres_compactage.sh
- verifie_synchro_fork.sh
- pre-commit
- sgconfig.yml
- run.sh
- merge-factory.sh
- app.d.ts
- postcss.config.js
- BleFingerprintCollection.h
- vite.config.ts
- commun/__init__.py
- outils_espresense/__init__.py
- tests/__init__.py
- FingerprintLease
- test_median_iqr.cpp
- Enrollment.cpp
- Color
- PinMode
- .__init__
- ref_node_fs
- Reading
- WindowStats
- merge-factory.sh
- sgconfig.yml
- run.sh
- merge-factory.sh
- app.d.ts

## God Nodes (most connected - your core abstractions)
1. `string()` - 209 edges
2. `BleFingerprint` - 89 edges
3. `toStr()` - 43 edges
4. `LED` - 41 edges
5. `Param` - 35 edges
6. `millis()` - 35 edges
7. `Advert` - 34 edges
8. `AdaptivePercentileRSSI` - 30 edges
9. `pub()` - 29 edges
10. `Conception du squelette du fork ESPresense` - 26 edges

## Surprising Connections (you probably didn't know these)
- `Action flash --premier (effacement + flash par cable)` --references--> `flasher_cable()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Lecon : un faux d'appareil reproduit les refus du vrai firmware` --references--> `FauxModule`  [INFERRED]
  tasks/lessons.md → outils_espresense/tests/faux_module.py
- `A1 : Lecture du .cenv (commun/cenv.py)` --references--> `lire_cenv()`  [INFERRED]
  tasks/plans/outil-module.md → outils_espresense/commun/cenv.py
- `A1 : Lecture du .cenv (commun/cenv.py)` --references--> `trouver_cenv()`  [INFERRED]
  tasks/plans/outil-module.md → outils_espresense/commun/cenv.py
- `Action sauvegarde (reglages + modele materiel, secrets en @secret)` --references--> `sauvegarder()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/sauvegarde.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Deploiement du module cuisine (compte MQTT, .cenv, premier flash, mise a jour reseau)** — tasks_plans_module_cuisine_a1, tasks_plans_module_cuisine_a2, tasks_plans_module_cuisine_a3, tasks_plans_module_cuisine_a4 [EXTRACTED 1.00]
- **Fork commit and push gate (commite, controleur-secrets, verificateur-plans, preparateur-push)** — _claude_commands_commite, _claude_agents_controleur_secrets, _claude_agents_verificateur_plans, _claude_agents_preparateur_push [EXTRACTED 1.00]
- **Cycle de deploiement d'un module depuis son .cenv** — docs_superpowers_specs_2026_12_13_squelette_depot_design_action_compile, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_flash, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_wifi, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_regle, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_sauvegarde [EXTRACTED 1.00]
- **Sequence du premier deploiement : flash --premier, wifi, regle --mdp, sauvegarde** — outils_docs_guides_outils_module_premier_déploiement_d_un_module, outils_docs_guides_outils_module_action_flash_premier, outils_docs_guides_outils_module_action_wifi, outils_docs_guides_outils_module_action_regle_mdp, outils_docs_guides_outils_module_action_sauvegarde [EXTRACTED 1.00]
- **Plans suivis selon le format de tasks/plans et son index** — tasks_plans__format, tasks_plans_annuaire, tasks_plans_berry_etude, tasks_plans_configurateur_env, tasks_plans_contributions_amont, tasks_plans_etiquettes_qr, tasks_plans_module_cuisine, tasks_plans_partitions, tasks_plans_syslog [EXTRACTED 1.00]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret [INFERRED 0.85]
- **Protection des secrets du depot public** — tasks_plans_outil_module_a2_secrets_masquage [INFERRED 0.85]
- **Protection des secrets d'un depot public (chiffrement, regles de non-affichage, controle avant push)** — tasks_plans_socle_depot_a2, tasks_lessons_affichage_secrets, tasks_lessons_mac_en_clair, tasks_lessons_git_log_no_textconv, tasks_plans_socle_depot_bilan [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]
- **Suivi de la progression des plans (analyseur, calcul, index, page Plans de l'annuaire)** — tasks_readme_index_plans_mjs, tasks_readme_calcul_avancement, tasks_readme, tasks_plans_annuaire_a3 [INFERRED 0.85]

## Communities (194 total, 27 thin omitted)

### Community 0 - "test_ksensor.cpp"
Cohesion: 0.06
Nodes (42): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+34 more)

### Community 1 - "AdaptivePercentileRSSI"
Cohesion: 0.06
Nodes (49): parseBleSensorManufacturerData(), parseBleSensorServiceData(), acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16() (+41 more)

### Community 2 - "Découverte MQTT et horodatage"
Cohesion: 0.05
Nodes (46): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+38 more)

### Community 3 - "Empreintes BLE"
Cohesion: 0.03
Nodes (40): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+32 more)

### Community 4 - "main/globals.h"
Cohesion: 0.07
Nodes (41): AcquireNext(), acquireSlot(), addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, CleanupOldFingerprints() (+33 more)

### Community 5 - "BleFingerprintCollection.cpp"
Cohesion: 0.11
Nodes (34): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+26 more)

### Community 6 - "Serveur HTTP du module"
Cohesion: 0.06
Nodes (45): chalk, change-case, @gfx/zopfli, jsdom, mime, nodemon, postcss, @rollup/plugin-strip (+37 more)

### Community 7 - "UI palette de commandes"
Cohesion: 0.09
Nodes (30): slugify(), SendDiscovery(), Loop(), SendOnline(), sendState(), sendTelemetry(), announce(), chipModel() (+22 more)

### Community 8 - "CI build de l'UI"
Cohesion: 0.06
Nodes (40): active, activeKey, back(), close(), configList, configsReady, current, deviceList (+32 more)

### Community 9 - "Pile BLE NimBLE"
Cohesion: 0.08
Nodes (23): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte(), adcMilliVolts() (+15 more)

### Community 10 - "CI build firmware"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 11 - "UI dépendances de build"
Cohesion: 0.09
Nodes (7): AsyncMqttClient, TCallbackBool, TCallbackFingerprint, BleFingerprint, FreeDeleter, mallocArray(), MallocPtr

### Community 12 - "Conception du squelette du fork ESPresense"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 13 - "Réglages SPIFFS et GPIO"
Cohesion: 0.11
Nodes (13): annoncer_url(), flasher_url(), ip_du_pc(), redemarrer(), appliquer_modele(), ecrire(), essayer_modele(), lire_modele() (+5 more)

### Community 14 - "Bus I2C"
Cohesion: 0.10
Nodes (14): Action regle (essai a blanc, diff, confirmation, ecriture), lire_types(), typer(), masquer(), resoudre(), executer(), journaliser(), main() (+6 more)

### Community 15 - "UI coquille Svelte"
Cohesion: 0.12
Nodes (30): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+22 more)

### Community 16 - "PowerMonitor.cpp"
Cohesion: 0.06
Nodes (8): AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, ReadPeerIrk(), SetModelNumber(), StopAdvertising()

### Community 17 - "HIL CrowCI"
Cohesion: 0.09
Nodes (19): svelte, svelte@^5.60.2, displayIcon, IconDef, icons, name, props, Item (+11 more)

### Community 18 - "SerialImprov.cpp"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 19 - "module.py"
Cohesion: 0.10
Nodes (4): FauxModule, TestFlash, creer(), TestSauvegarde

### Community 20 - "BleFingerprint.h"
Cohesion: 0.11
Nodes (20): bracketed(), Credentials, given, pass, url, user, fromParts(), isUrl() (+12 more)

### Community 21 - "Écran"
Cohesion: 0.11
Nodes (14): _decoder(), envoyer_wifi(), lire_trames(), _ouvrir(), _paquet(), PortOccupe, _rpc(), trame_etat() (+6 more)

### Community 22 - "Tests AHTX0"
Cohesion: 0.14
Nodes (25): AppendChecksum(), BuildInfoResponse(), BuildRPCResponse(), BuildStateResponse(), DecodeWifiCredentials(), PacketBuffer, data, size (+17 more)

### Community 23 - "Batterie et ADC"
Cohesion: 0.11
Nodes (23): add(), checkbox(), dropdown(), Endpoint, name, params, file(), findOrCreate() (+15 more)

### Community 24 - "CI Claude"
Cohesion: 0.10
Nodes (13): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+5 more)

### Community 25 - "UI enrôlement"
Cohesion: 0.13
Nodes (11): commande_build(), compiler(), environnement_idf(), fork_defs(), garder_variable(), idf_py(), python_idf(), sans_msys() (+3 more)

### Community 26 - "test_migration.cpp"
Cohesion: 0.11
Nodes (13): Display, Added(), Close(), Command(), Connected(), Counting(), Input(), Left() (+5 more)

### Community 27 - "Capteur SCD30"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 28 - "index_plans.mjs"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 29 - "HIL verbeux"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 30 - "CI lien alpha des PR"
Cohesion: 0.09
Nodes (15): Command(), Loop(), readFrame(), SendDiscovery(), SerialReport(), waitLevel(), Loop(), SendDiscovery() (+7 more)

### Community 31 - "LEDs"
Cohesion: 0.10
Nodes (21): command(), crc(), decode(), Loop(), Phase, Busy, Disabled, Idle (+13 more)

### Community 32 - "Sorties et logique de sortie"
Cohesion: 0.09
Nodes (17): busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration(), sendSensorDiscovery() (+9 more)

### Community 33 - "Release drafter"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 34 - "CI revue Claude"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 35 - "UI stores et thème"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 36 - "+page.svelte"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 37 - "URL MQTT et rapports"
Cohesion: 0.12
Nodes (21): vite, vite@^8.0.16, Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats (+13 more)

### Community 38 - "release-drafter.yml"
Cohesion: 0.17
Nodes (24): esp32Pins(), parse(), test_check_pins_on_stored_values(), test_chip_is_exact_lowercase_name(), test_chip_mismatch_rejected(), test_chip_optional_without_pins(), test_dropdown_index_range_enforced(), test_ethernet_board_template() (+16 more)

### Community 39 - "defaults.h"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 40 - "Settings.cpp"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 41 - "test_settings_template.cpp"
Cohesion: 0.11
Nodes (18): Hook pre-commit scripts/git-hooks/pre-commit, Secrets (depot PUBLIC, git-crypt), Action compile (rejoue build.sh avec FORK_DEFS), Action flash (cable puis voie URL de mise a jour), Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Action sauvegarde (GET /wifi/*, /json/template, secrets remplaces), Action wifi (Improv sur le port), Fichier .cenv (INI : [module], [compilation], [reglages], [wifi]) (+10 more)

### Community 42 - "Ble.h"
Cohesion: 0.12
Nodes (14): Param, board, init, max, min, name, onDisk, options (+6 more)

### Community 43 - "LEDs.cpp"
Cohesion: 0.16
Nodes (21): advance(), onFindKey(), startFind(), tagFingerprint(), Device, unstableId(), Candidate, FOLLOW (+13 more)

### Community 44 - "cpp.ts"
Cohesion: 0.09
Nodes (16): Column, {
        columns,
        rows,
        classNameTable = "",
        classNameTh = "",
        classNameTd = "",
        rowClass = "cursor-pointer",
        rowClassFn = undefined,
        sortBy = "",
        filterSelections = $bindable({} as Record<string, any>),
        onclickRow
    }, filteredRows, filterOptions, handleRowClick(), isInteractiveTarget(), lastPropSortBy, Props (+8 more)

### Community 45 - "flawfinder-analysis.yml"
Cohesion: 0.19
Nodes (8): hexStr(), prefixExists(), beaconUuid(), ble_ll_resolv_rpa(), BleFingerprint::BleFingerprint(), bt_encrypt_be(), queryBackoffMs(), startsWith()

### Community 46 - "Addressable.h"
Cohesion: 0.15
Nodes (13): Cenv, nom_sauvegarde(), purger(), sauvegarder(), charger_valeurs(), ecrire_valeur(), A1 : Lecture du .cenv (commun/cenv.py), A2 : Secrets et masquage (commun/secrets.py) (+5 more)

### Community 47 - "check_stack_allocations.py"
Cohesion: 0.09
Nodes (3): bssid(), hostname(), macAddress()

### Community 48 - "Network.cpp"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 49 - "ui-tests.yml"
Cohesion: 0.15
Nodes (11): checkForUpdates(), firmwareUpdate(), getFirmwareUrl(), getVersionMarker(), giveUp(), headEvent(), Loop(), Setup() (+3 more)

### Community 50 - "millis"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 51 - "test_ibeacon.cpp"
Cohesion: 0.14
Nodes (13): cmd(), Loop(), Setup(), Command(), applySel(), attach(), Loop(), pubValue() (+5 more)

### Community 52 - "JSON HTTP et capteur AHTX0"
Cohesion: 0.16
Nodes (18): options, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, okJson(), PaletteState (+10 more)

### Community 53 - "cstdint"
Cohesion: 0.11
Nodes (7): Advert, addr, data, eventType, len, rssi, svcDataWidth()

### Community 54 - "ha-discovery.yml"
Cohesion: 0.11
Nodes (14): SendDiscovery(), SendDiscovery(), SendDiscovery(), SendDiscovery(), Command(), Loop(), readTemp(), SendDiscovery() (+6 more)

### Community 55 - "find.ts"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 56 - "TemplateImport.svelte"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 57 - "main/Settings.h"
Cohesion: 0.18
Nodes (13): Command(), Connected(), ConnectToWifi(), Count(), Counting(), findBulb(), indexOf(), Motion() (+5 more)

### Community 58 - "CMakeLists.txt"
Cohesion: 0.14
Nodes (19): Action compile (build/<env>/, defines de [compilation]), Action flash --premier (effacement + flash par cable), Action flash par le reseau (binaire servi sur le port 8266), Action regle --mdp (mqtt_user/mqtt_pass par /wifi/main), Action sauvegarde (reglages + modele materiel, secrets en @secret), Action wifi (Improv sur port serie), Adresse du module rangee en secret (adresse_<env>), Carte en USB natif (-cdc) : port qui redemarre et change (+11 more)

### Community 59 - "rssi.h"
Cohesion: 0.15
Nodes (7): Addressable, cnt, pin, strip, type, getStripConfig(), scale()

### Community 60 - "ast-grep.yml"
Cohesion: 0.16
Nodes (8): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size()

### Community 61 - "auto-assign.yml"
Cohesion: 0.11
Nodes (5): ecrire_adresse(), flasher_cable(), ip_dans_journal(), ServeurUnique, A6 : Flash par cable et par URL

### Community 62 - "AHTX0.cpp"
Cohesion: 0.16
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 63 - "test_heap_watchdog.cpp"
Cohesion: 0.20
Nodes (8): git(), main(), proteges(), valeurs_connues(), build_filters(), calibration(), evaluate(), traces()

### Community 64 - "wifi-network.spec.ts"
Cohesion: 0.14
Nodes (7): eddystone1mRssi(), nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference()

### Community 65 - "SensirionSCD4x.cpp"
Cohesion: 0.16
Nodes (11): connectToMqtt(), loop(), loopTask(), onAdvert(), reconnect(), reportBuffer(), reportDevice(), reportLoop() (+3 more)

### Community 66 - "main.cpp"
Cohesion: 0.22
Nodes (10): handleImprovPacket(), isWifiProvisioned(), Loop(), parseWiFiCommand(), readByte(), sendImprovInfoResponse(), sendImprovRPCResponse(), sendImprovStateResponse() (+2 more)

### Community 67 - "pr-labeler.yml"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 68 - "pr-labeler.yml"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 69 - "stack-usage.yml"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 70 - "Inputs.cpp"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 71 - "README.md"
Cohesion: 0.15
Nodes (6): main(), main(), parse_args(), serve(), update_progress(), open_port()

### Community 72 - "pathlib"
Cohesion: 0.12
Nodes (7): addrEq(), AdvertCallback, Callbacks, Init(), SetCallbacks(), uuidEq(), requestData()

### Community 73 - "DataTable.svelte"
Cohesion: 0.15
Nodes (11): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Agent diagnostic-synchro-fork, Synchro du fork (hook verifie_synchro_fork.sh), Conception du squelette du fork ESPresense, Arborescence du fork (modules/, outils_espresense/, outils_docs/, secrets/, tasks/), Buts du squelette (module depuis un seul .cenv, synchro amont, aucun secret), Compte MQTT espresense a creer sur le broker (+3 more)

### Community 74 - "parseBleSensorServiceData"
Cohesion: 0.15
Nodes (15): hexStrRev(), hextob(), hextostr(), kebabify(), lower(), ltrim(), normalizeWordSeparators(), rtrim() (+7 more)

### Community 75 - "RSSI_CALIBRATION.md"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 76 - "2026-12-13-squelette-depot-design.md"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 77 - "DS18B20Sensor.cpp"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 78 - "dispatch.yml"
Cohesion: 0.21
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker), Per-board offsets live in templates, measured against a reference board (+7 more)

### Community 79 - "ui-build-cleanup.yml"
Cohesion: 0.20
Nodes (10): setup(), put(), migrateI2cBus(), migrateMqttUrl(), migrateSettings(), MigrationDefaults, legacyRxAdjRssi, v4I2cScl (+2 more)

### Community 80 - "Secrets et commits du fork"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 81 - "NTP.cpp"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 82 - "SinglePWM.h"
Cohesion: 0.20
Nodes (12): checkPins(), parseTemplate(), pinProblem(), PinRules, adc1, exists, output, reserved (+4 more)

### Community 83 - "Ble.h"
Cohesion: 0.20
Nodes (13): cmd16(), crc8(), detectSHT3x(), detectSHT4x(), Kind, NONE, SHT3X, SHT4X (+5 more)

### Community 84 - "memory.md"
Cohesion: 0.17
Nodes (16): Exclusions Defender (C:\esp, ~/.espressif, build\), Lecons du depot ESPresense, Lecon : ne jamais imprimer une ligne d'un fichier de secrets, Lecon : premier build de 36 min, journal hors racine, Lecon : commiter le travail du fork avant git merge upstream/main, Lecon : settings.json ecrase par cp (fusionner, pas remplacer), Lecon : identite des commits en adresse noreply avant push public, Lecon : ne jamais commiter d'en-tetes UI regeneres (+8 more)

### Community 85 - "dependabot.yml"
Cohesion: 0.20
Nodes (14): Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent preparateur-push (pre-push verdict, read-only), Pre-push checks on origin/master..HEAD range (secrets, forbidden files, upstream files), Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /commite (fork commit and push rules) (+6 more)

### Community 87 - "test_tele_json.cpp"
Cohesion: 0.20
Nodes (3): Logger, loggerVprintf(), tcpWrite()

### Community 88 - "outil-module.md"
Cohesion: 0.20
Nodes (4): SinglePWM, inited, inverted, pin

### Community 89 - "AGENTS.md"
Cohesion: 0.23
Nodes (6): addrStr(), Client, conn, StopScan(), waitPending(), requestData()

### Community 90 - "benchmark_rssi.py"
Cohesion: 0.17
Nodes (13): Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN, Non teste : tampons RX statiques 6 vers 4 (3,2 Ko), Vrais transitoires de heap : tampons d'envoi lwIP et mbedTLS (~17 Ko), Etude : Berry dans ESPresense (+5 more)

### Community 91 - "BUILDING.md"
Cohesion: 0.14
Nodes (12): Output, fixed, index, input, inverted, lastInput, name, pin (+4 more)

### Community 92 - "parseBleSensorManufacturerData"
Cohesion: 0.21
Nodes (9): outputLevel(), outputParsePayload(), outputPowerOnState(), test_bad_payload_leaves_output_alone(), test_level(), test_payloads(), test_power_on_off_and_on_ignore_last(), test_power_on_restore() (+1 more)

### Community 93 - "+page.svelte"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 94 - "BUILDING.md"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 95 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.20
Nodes (14): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils, Nommage des envs et modules Tasmota et WLED (+6 more)

### Community 96 - "REPRISES_DEPOTS_VOISINS.md"
Cohesion: 0.19
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction) (+2 more)

### Community 97 - "unity"
Cohesion: 0.21
Nodes (12): BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector), components/utils CMakeLists.txt (ESP-IDF component), string_utils.cpp (utils component source) (+4 more)

### Community 98 - "REPRISES_DEPOTS_VOISINS.md"
Cohesion: 0.15
Nodes (7): SerialReport(), SerialReport(), SerialReport(), SerialReport(), SerialReport(), getNowMs(), toStr()

### Community 99 - "README.md"
Cohesion: 0.24
Nodes (7): Command(), ConnectToWifi(), live(), Loop(), publish(), SendDiscovery(), SendOnline()

### Community 100 - "test_cse7766.cpp"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 101 - "test_scan.py"
Cohesion: 0.18
Nodes (11): Agent analyste-journaux-build (read-only build log analyst), Frequent ESP-IDF build/flash failure causes catalogue, Agent local memory (memory: local, facts with proof, no secrets), Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master, Rule: npm run build in ui/ regenerates main/ui_*.h, Web UI build (npm run build, Node 22+, committed ui_*.h headers) (+3 more)

### Community 102 - "package.json"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 103 - "bug_report.yml"
Cohesion: 0.20
Nodes (4): close, runUpdate(), task(), tcpTask()

### Community 104 - "Réglages SPIFFS et GPIO"
Cohesion: 0.21
Nodes (12): Command(), onMqttMessage(), setMqttUrl(), ConnectToWifi(), clampRssi(), exists(), path(), remove() (+4 more)

### Community 105 - "sauvegarde.py"
Cohesion: 0.33
Nodes (7): cse24(), cseDecode(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 106 - "BME280.cpp"
Cohesion: 0.18
Nodes (10): Input, index, inverted, last, lastMillis, name, pin, pull (+2 more)

### Community 107 - "BMP180.cpp"
Cohesion: 0.24
Nodes (11): Retrait de MSYSTEM avant ESP-IDF (Git Bash), Lecon : MAC, IP privee ou nom d'hote seulement dans secrets/, Lecon : sous-processus ESP-IDF via sans_msys(), Plan Socle du fork ESPresense (clos), Socle A3 : Defines propres a un module (fork_envs.cmake, FORK_DEFS), Socle A4 : Arborescence et .cenv de base, Socle A5 : CLAUDE.md du fork et Ponytail, Socle A7 : Premier commit et push du fork (+3 more)

### Community 108 - "BMP280.cpp"
Cohesion: 0.36
Nodes (4): lire_cenv(), trouver_cenv(), ecrit(), TestCenv

### Community 110 - "PinSelect.svelte"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 111 - "feature_request.yml"
Cohesion: 0.20
Nodes (7): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Binaire sous 1920 Ko (app0/app1 0x1E0000), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), FORK_DEFS et cache CMake (-DFORK_DEFS= pour les retirer)

### Community 113 - "masquer"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 114 - "Ble.cpp"
Cohesion: 0.27
Nodes (5): apply(), findParam(), serializeBoard(), spec(), templatable()

### Community 115 - "Cenv"
Cohesion: 0.31
Nodes (8): compensateH(), compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 116 - "Settings.cpp"
Cohesion: 0.31
Nodes (8): computeB5(), Loop(), readCalibration(), readRawPressure(), readRawTemperature(), readSensor(), SerialReport(), Setup()

### Community 117 - "Entrées GPIO et boutons"
Cohesion: 0.20
Nodes (9): Addressable::Addressable(), ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status (+1 more)

### Community 118 - "Plan socle-depot : socle du fork ESPresense"
Cohesion: 0.31
Nodes (7): parseTeltonikaEye(), test_battery_only(), test_low_battery_without_voltage(), test_negative_temperature(), test_rejects_other_frames(), test_truncated_field_is_not_read(), test_wiki_example_all_sensors()

### Community 119 - "Communauté 119"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 120 - "LED.h"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 121 - "Network.cpp"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 122 - "test_native_ble_axis_disabled/test_main.cpp"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 123 - "SensirionSGP30.cpp"
Cohesion: 0.33
Nodes (7): compensateP(), compensateT(), Loop(), readCalibration(), SendDiscovery(), Setup(), takeForcedMeasurement()

### Community 124 - "SettingsTemplate.h"
Cohesion: 0.33
Nodes (5): beaconMajor(), beaconMinor(), onConnect(), SendDiscovery(), Setup()

### Community 125 - "package.json"
Cohesion: 0.53
Nodes (7): find(), formValue(), getHandler(), postHandler(), sendJson(), sendText(), uriPath()

### Community 126 - "_FORMAT.md"
Cohesion: 0.22
Nodes (8): SettingSpec, max, min, options, pin, pinFields, type, registry()

### Community 127 - "device-enrollment.spec.ts"
Cohesion: 0.39
Nodes (7): calculateLux(), Loop(), readChannels(), readLuminosity(), readWord(), setGain(), Setup()

### Community 128 - "improv.py"
Cohesion: 0.22
Nodes (9): Etiquettes QR de Tasmota (seuils de lisibilite), Configurateur d'environnement, A1 Formulaire a volets pour le .cenv, A2 Ecriture du .cenv avec differentiel, Etiquettes QR des modules, A1 Firmware : define QR_TEXTE et page UI, A2 Outil d'impression des etiquettes, ui/src/app.html (gabarit SvelteKit) (+1 more)

### Community 129 - "scan.py"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 130 - "docs-screenshots.js"
Cohesion: 0.39
Nodes (9): Plan Annuaire des outils (port 7610), Annuaire A1 : Noyau (registre, presence, lancement/arret, console, port 7610), Annuaire A2 : Tuile Module (cinq actions, differentiel avant ecriture), Annuaire A3 : Progression des plans (page Plans), Annuaire A4 : Bancs (registre, lanceur, securite origine/jeton), Modele : annuaire du fork WLED (registre dataclass, presence par PID, acces 127.0.0.1 ou jeton), Suivi des plans de travail (tasks/README.md), Calcul de l'avancement (moyenne des % des actions A<n>) (+1 more)

### Community 131 - "auto_assign.yml"
Cohesion: 0.31
Nodes (8): Cles localStorage theme et darkMode, Script inline d'initialisation du theme clair/sombre, Tests Playwright de l'UI ESPresense (README), Couverture actuelle et TODO (Settings, navigation, mode sombre, WebSocket), data-table.spec.ts : composant DataTable (tri, filtre, lignes, etats vides), hardware.spec.ts : page Hardware (formulaire, sauvegarde, redemarrage, erreurs), Endpoints API mockes : /wifi/hardware, /wifi/extras, /json, /json/devices, /json/configs, /restart, /ws, Playwright (outil de tests de bout en bout)

### Community 132 - "stale.yml"
Cohesion: 0.29
Nodes (8): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine, Mesures du premier build esp32s3 (36 min, 1 551 264 octets), Piege : sdkconfig deja present masque sdkconfig.defaults*

### Community 133 - "BTHome.h"
Cohesion: 0.43
Nodes (5): Loop(), readSensor(), Setup(), status(), waitIdle()

### Community 134 - "idf_component.yml"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 135 - "Mise à jour HTTPS OTA"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 136 - "Network.cpp"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 137 - "PLATFORM_ROADMAP.md"
Cohesion: 0.25
Nodes (8): SettingType, Bool, Dropdown, Float, Int, Json, Password, String

### Community 138 - "tsconfig.json"
Cohesion: 0.36
Nodes (8): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan

### Community 139 - "hardware.spec.ts"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 140 - "adaptive_reporting_plan.md"
Cohesion: 0.33
Nodes (7): Plans a ouvrir (socle-depot, outil-module, module-cuisine, annuaire, ...), Plan Module ESPresense de la cuisine (rdc), Cuisine A1 : Compte MQTT du broker (ACL espresense/#), Cuisine A2 : Fichier du module esp32s3-rdc-cuisine.cenv, Cuisine A3 : Premier deploiement (flash --premier, wifi, regle, sauvegarde), Cuisine A4 : Mise a jour par le reseau (flash voie URL), Carte ESP32-S3 16 Mo flash / 8 Mo PSRAM (CH343 UART), env esp32s3-rdc-cuisine

### Community 141 - "parseur-plan.mjs"
Cohesion: 0.29
Nodes (5): connect(), ethHasIp(), onEth(), onWifi(), waitForIp()

### Community 142 - "vector"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 143 - "commande_build"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 144 - "parseGoveeH5105"
Cohesion: 0.67
Nodes (5): integer(), measurement(), objectSize(), parseV1(), parseV2()

### Community 145 - "command-palette.spec.ts"
Cohesion: 0.38
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 146 - "test_rssi_filter.cpp"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 147 - "Network.cpp"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 148 - "FUNDING.yml"
Cohesion: 0.29
Nodes (6): ACL du broker : espresense/# absent des droits des cartes, Topics MQTT publies par un module ESPresense, Syslog Tasmota et miroir TCP 6053 d'ESPresense, Journaux des modules vers le serveur syslog, A1 Relais TCP 6053 vers syslog UDP, A2 Recepteur syslog

### Community 149 - "CMakeLists.txt"
Cohesion: 0.29
Nodes (7): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S3 Tier 1, Support tiers (Tier 1, Tier 2, help wanted, not on roadmap)

### Community 150 - "flasher_url"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 151 - "BleFingerprint.h"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 152 - "agent.sh"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 153 - "build.sh"
Cohesion: 0.33
Nodes (5): GetRole(), Role, Button, Motion, Switch

### Community 154 - "flash.sh"
Cohesion: 0.33
Nodes (5): Color, blue, green, red, white

### Community 155 - "Network.cpp"
Cohesion: 0.33
Nodes (6): Aiguillage de la documentation du fork, Situation : compiler ou flasher sous Windows, Situation : commit refuse par le hook pre-commit, Situation : creer un module, remplir un .cenv, Situation : deployer ou regler un module, Situation : ajouter ou utiliser un secret

### Community 156 - "util.h"
Cohesion: 0.40
Nodes (4): dnsIP(), ipToStr(), localIP(), portal()

### Community 157 - "unity_stubs.c"
Cohesion: 0.40
Nodes (5): ImprovPacketByte, Length, PacketType, RPC_CommandType, Version

### Community 158 - "+layout.ts"
Cohesion: 0.40
Nodes (5): ImprovPacketType, Current_State, Error_State, RPC_Command, RPC_Response

### Community 159 - "index_plans_edition.sh"
Cohesion: 0.40
Nodes (5): PinUse, Analog, Input, None, Output

### Community 160 - "rappel_apres_compactage.sh"
Cohesion: 0.40
Nodes (5): PinMode, INPUT, INPUT_PULLDOWN, INPUT_PULLUP, OUTPUT

### Community 161 - "verifie_synchro_fork.sh"
Cohesion: 0.50
Nodes (5): Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Outil de partitions, A1 Import de l'outil de partitions de Tasmota

### Community 162 - "pre-commit"
Cohesion: 0.60
Nodes (3): do_GET(), do_POST(), repondre()

### Community 163 - "sgconfig.yml"
Cohesion: 0.40
Nodes (4): Result, changes, err, ok

### Community 167 - "postcss.config.js"
Cohesion: 0.50
Nodes (3): Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent preparateur-push

### Community 168 - "BleFingerprintCollection.h"
Cohesion: 0.67
Nodes (3): initEthernet(), installRmii(), installSpiEth()

### Community 169 - "vite.config.ts"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 170 - "commun/__init__.py"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

### Community 171 - "outils_espresense/__init__.py"
Cohesion: 0.50
Nodes (4): OutputPowerOn, Off, On, Restore

### Community 172 - "tests/__init__.py"
Cohesion: 0.50
Nodes (4): ImprovRPCType, Command_Wifi, Request_Info, Request_State

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to

## Knowledge Gaps
- **302 isolated node(s):** `count`, `estimate`, `head`, `lastRateCheck`, `MAX_READINGS` (+297 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1224 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **27 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Conception du squelette du fork ESPresense` connect `DataTable.svelte` to `improv.py`, `verifie_synchro_fork.sh`, `test_settings_template.cpp`, `adaptive_reporting_plan.md`, `feature_request.yml`, `FUNDING.yml`, `benchmark_rssi.py`?**
  _High betweenness centrality (0.254) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `count`, `estimate`, `head` to the rest of the system?**
  _302 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `test_ksensor.cpp` be split into smaller, more focused modules?**
  _Cohesion score 0.061569416498993966 - nodes in this community are weakly interconnected._
- **Why does `Memory : idees deja essayees (heap)` connect `benchmark_rssi.py` to `UI dépendances de build`, `Batterie et ADC`, `BleFingerprintCollection.cpp`, `UI palette de commandes`?**
  _High betweenness centrality (0.251) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Param` (e.g. with `getHandler()` and `postHandler()`) actually correct?**
  _`Param` has 2 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._