# Graph Report - ESPresense-1  (2026-12-14)

## Corpus Check
- 2 files · ~0 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3210 nodes · 5986 edges · 189 communities (159 shown, 30 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 600 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Plan outil-module (sauvegarde, compilati
- AdaptivePercentileRSSI
- index_plans.mjs
- BleFingerprint
- HttpWebServer.cpp
- package.json
- BleFingerprint.cpp
- Outputs.cpp
- Settings.cpp
- CommandPalette.svelte
- with
- Ble.cpp
- with
- flash.py
- improv.py
- I2C.cpp
- test_settings_template.cpp
- #lib
- main.h
- pub()
- module.py
- mqtt.cpp
- steps
- Outil de module
- test_serial_improv_packets.cpp
- GUI.cpp
- SerialImprov.cpp
- Conception du squelette du fork ESPresen
- sauvegarde.py
- idf.py
- permissions
- SettingSpec
- string()
- devices/+page.svelte
- test_migration.cpp
- test_ksensor.cpp
- LED
- TestRegle
- test_ahtx0.cpp
- Battery.cpp
- steps
- with
- Logger.cpp
- millis()
- .github/release-drafter.yml
- with
- cpp.ts
- hardware/+page.svelte
- steps
- find.ts
- DataTable.svelte
- Advert
- Network.cpp
- flawfinder
- Addressable
- main/mqtt.h
- steps
- Param
- stores.ts
- check_stack_allocations.py
- espota.py
- sendSensorDiscovery()
- Updater.cpp
- steps
- test_ibeacon.cpp
- util.h
- TemplateImport.svelte
- steps
- env
- test_heap_watchdog.cpp
- @playwright/test
- .github/pr-labeler.yml
- workflows/pr-labeler.yml
- stack-usage.yml
- Client
- LEDs.cpp
- TESTING.md (CI gates, host tests, HIL, c
- with
- cleanup
- SinglePWM.cpp
- SHT.cpp
- Command /commite (fork commit and push r
- vector
- PowerMonitor.cpp
- parseBleSensorServiceData()
- Memory : idees deja essayees (heap)
- .setId()
- updates
- toStr()
- parseBleSensorManufacturerData()
- defaults.h
- ControlType
- test_tele_json.cpp
- Reprises des depots voisins (Tasmota, WL
- AGENTS.md (repo guidelines for agents)
- BUILDING.md (ESP-IDF build, UI, releases
- Enrollment.cpp
- network/+page.svelte
- Agent diagnostic-synchro-fork (read-only
- unguarded-xsemaphoretake.yml
- FingerprintLease
- unity
- benchmark_rssi.py
- test_cse7766.cpp
- AXP192.cpp
- Input
- TestSecrets
- TestScan
- scripts
- Regles de l'amont (AGENTS.md)
- bug_report.yml
- BME280.cpp
- BMP180.cpp
- parseTeltonikaEye()
- PinSelect.svelte
- test_rssi_ref.cpp
- string_utils.cpp
- test_native_ble_axis_disabled/test_main.
- feature_request.yml
- ble_uuid_any_t
- Pending
- .fill()
- BleFingerprintCollection.cpp
- DeviceConfig
- BMP280.cpp
- getHandler()
- TSL2561.cpp
- Etiquettes QR des modules
- TestModuleHttp
- vitest
- Tests Playwright de l'UI ESPresense (REA
- Compiler et flasher ESPresense sous Wind
- Config()
- Approche 3 retenue : Improv pour le Wi-F
- AHTX0.cpp
- SpiEthBoard
- Phase
- SensirionSCD4x.cpp
- SensirionSGP30.cpp
- SettingType
- Format des plans suivis (tasks/plans)
- MockWebSocket
- connect()
- auto_assign.yml
- stale.yml
- BleFingerprint
- parseGoveeH5105()
- dependencies
- EthBoard
- Journaux des modules vers le serveur sys
- Support tiers (Tier 1, Tier 2, help want
- tsconfig.json
- hardware.spec.ts
- BleFingerprint::report() adaptive interv
- deleteConfig()
- ipToStr()
- Color
- Outil de partitions
- TestFlash
- command-palette.spec.ts
- chr()
- Commits et push (francais sans accents, 
- initEthernet()
- FUNDING.yml
- docs_ref
- main/CMakeLists.txt (composant main)
- agent.sh
- build.sh
- flash.sh
- FingerprintLock
- scanNetworks()
- +layout.ts
- index_plans_edition.sh
- rappel_apres_compactage.sh
- verifie_synchro_fork.sh
- FieldLock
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
- `Action sauvegarde (reglages + modele materiel, secrets en @secret)` --references--> `sauvegarder()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/sauvegarde.py
- `Action flash par le reseau (binaire servi sur le port 8266)` --references--> `flasher_url()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Action flash --premier (effacement + flash par cable)` --references--> `flasher_cable()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Masquage de known_irks et known_macs dans les sauvegardes` --references--> `masquer()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/secrets.py
- `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` --references--> `slugify()`  [INFERRED]
  tasks/plans/module-cuisine.md → components/utils/string_utils.cpp

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Fork commit and push gate (commite, controleur-secrets, verificateur-plans, preparateur-push)** — _claude_commands_commite, _claude_agents_controleur_secrets, _claude_agents_verificateur_plans, _claude_agents_preparateur_push [EXTRACTED 1.00]
- **Cycle de deploiement d'un module depuis son .cenv** — docs_superpowers_specs_2026_12_13_squelette_depot_design_action_compile, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_flash, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_wifi, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_regle, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_sauvegarde [EXTRACTED 1.00]
- **Actions de module.py (compile, sauvegarde, flash, wifi, regle)** — tasks_plans_outil_module_module_py, tasks_plans_outil_module_a4_compilation_idf, tasks_plans_outil_module_a5_sauvegarde, tasks_plans_outil_module_a6_flash, tasks_plans_outil_module_a7_wifi_improv, tasks_plans_outil_module_a8_regle_journal [EXTRACTED 1.00]
- **Sequence du premier deploiement : flash --premier, wifi, regle --mdp, sauvegarde** — outils_docs_guides_outils_module_premier_déploiement_d_un_module, outils_docs_guides_outils_module_action_flash_premier, outils_docs_guides_outils_module_action_wifi, outils_docs_guides_outils_module_action_regle_mdp, outils_docs_guides_outils_module_action_sauvegarde [EXTRACTED 1.00]
- **Plans suivis selon le format de tasks/plans et son index** — tasks_plans__format, tasks_plans_annuaire, tasks_plans_berry_etude, tasks_plans_configurateur_env, tasks_plans_contributions_amont, tasks_plans_etiquettes_qr, tasks_plans_module_cuisine, tasks_plans_partitions, tasks_plans_syslog [EXTRACTED 1.00]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]
- **Chaîne anti-fuite de secrets du dépôt public** — tasks_plans_socle_depot_a2_git_crypt, tasks_plans_socle_depot_a2_valeurs_ini, tasks_plans_socle_depot_a2_scan_py, tasks_plans_socle_depot_a2_hook_pre_commit, tasks_plans_socle_depot_agent_controleur_secrets, tasks_plans_socle_depot_agent_preparateur_push [INFERRED 0.85]
- **Suivi de la progression des plans (analyseur, calcul, index, page Plans de l'annuaire)** — tasks_readme, tasks_plans_annuaire_a3 [INFERRED 0.85]

## Communities (189 total, 30 thin omitted)

### Community 0 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.06
Nodes (65): Agent diagnostic-synchro-fork, Synchro du fork (hook verifie_synchro_fork.sh), Plans a ouvrir (socle-depot, outil-module, module-cuisine, annuaire, ...), Journal du module cuisine, Entrée journal : écoute MQTT (2026-12-14 20:27), Entrée journal : flash par câble (2026-12-14 20:22), Entrées journal : réglages (annulé, 2 changés, rien à changer), Entrée journal : sauvegarde manuelle (2026-12-14 20:24) (+57 more)

### Community 1 - "AdaptivePercentileRSSI"
Cohesion: 0.07
Nodes (41): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+33 more)

### Community 2 - "index_plans.mjs"
Cohesion: 0.05
Nodes (46): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+38 more)

### Community 3 - "BleFingerprint"
Cohesion: 0.03
Nodes (40): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+32 more)

### Community 4 - "HttpWebServer.cpp"
Cohesion: 0.11
Nodes (33): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+25 more)

### Community 5 - "package.json"
Cohesion: 0.06
Nodes (45): chalk, change-case, @gfx/zopfli, jsdom, mime, nodemon, postcss, @rollup/plugin-strip (+37 more)

### Community 6 - "BleFingerprint.cpp"
Cohesion: 0.08
Nodes (9): uuidEq(), ble_ll_resolv_rpa(), bt_encrypt_be(), integer(), measurement(), objectSize(), parseV1(), parseV2() (+1 more)

### Community 7 - "Outputs.cpp"
Cohesion: 0.07
Nodes (32): outputLevel(), outputParsePayload(), OutputPowerOn, Off, On, Restore, outputPowerOnState(), Command() (+24 more)

### Community 8 - "Settings.cpp"
Cohesion: 0.08
Nodes (27): add(), apply(), checkbox(), dropdown(), Endpoint, name, params, file() (+19 more)

### Community 9 - "CommandPalette.svelte"
Cohesion: 0.06
Nodes (40): active, activeKey, back(), close(), configList, configsReady, current, deviceList (+32 more)

### Community 10 - "with"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 11 - "Ble.cpp"
Cohesion: 0.05
Nodes (12): AdvertCallback, AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, Callbacks, Init() (+4 more)

### Community 12 - "with"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 13 - "flash.py"
Cohesion: 0.08
Nodes (10): Action flash --premier (effacement + flash par cable), annoncer_url(), ecrire_adresse(), flasher_cable(), flasher_url(), ip_dans_journal(), ip_du_pc(), ServeurUnique (+2 more)

### Community 14 - "improv.py"
Cohesion: 0.10
Nodes (14): main(), _decoder(), envoyer_wifi(), lire_trames(), _ouvrir(), _paquet(), PortOccupe, _rpc() (+6 more)

### Community 15 - "I2C.cpp"
Cohesion: 0.12
Nodes (30): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+22 more)

### Community 16 - "test_settings_template.cpp"
Cohesion: 0.11
Nodes (31): upgradeTemplateKeys(), esp32Pins(), parse(), registry(), Result, changes, err, ok (+23 more)

### Community 17 - "#lib"
Cohesion: 0.09
Nodes (19): svelte, svelte@^5.60.2, displayIcon, IconDef, icons, name, props, Item (+11 more)

### Community 18 - "main.h"
Cohesion: 0.09
Nodes (3): AsyncMqttClient, TCallbackBool, TCallbackFingerprint

### Community 19 - "pub()"
Cohesion: 0.10
Nodes (22): inputs, getBuildTimestamp(), SendOnline(), app0Partition(), connectToMqtt(), loop(), loopTask(), reconnect() (+14 more)

### Community 20 - "module.py"
Cohesion: 0.14
Nodes (19): Action regle (essai a blanc, diff, confirmation, ecriture), redemarrer(), appliquer_modele(), essayer_modele(), lire_modele(), lire_reglages(), lire_types(), ModuleInjoignable (+11 more)

### Community 21 - "mqtt.cpp"
Cohesion: 0.11
Nodes (21): slugify(), SendDiscovery(), SendDiscovery(), announce(), chipModel(), commonDiscovery(), isOwnDiscovery(), onEvent() (+13 more)

### Community 22 - "steps"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 23 - "Outil de module"
Cohesion: 0.08
Nodes (32): Action compile (build/<env>/, defines de [compilation]), Action flash par le reseau (binaire servi sur le port 8266), Action regle --mdp (mqtt_user/mqtt_pass par /wifi/main), Action sauvegarde (reglages + modele materiel, secrets en @secret), Action wifi (Improv sur port serie), Adresse du module rangee en secret (adresse_<env>), Carte en USB natif (-cdc) : port qui redemarre et change, Codes de sortie 0/1/2 (2 = port serie tenu) (+24 more)

### Community 24 - "test_serial_improv_packets.cpp"
Cohesion: 0.14
Nodes (25): AppendChecksum(), BuildInfoResponse(), BuildRPCResponse(), BuildStateResponse(), DecodeWifiCredentials(), PacketBuffer, data, size (+17 more)

### Community 25 - "GUI.cpp"
Cohesion: 0.10
Nodes (13): Display, Added(), Close(), Command(), Connected(), Counting(), Input(), Left() (+5 more)

### Community 26 - "SerialImprov.cpp"
Cohesion: 0.09
Nodes (24): handleImprovPacket(), ImprovPacketByte, Length, PacketType, RPC_CommandType, Version, ImprovPacketType, Current_State (+16 more)

### Community 27 - "Conception du squelette du fork ESPresen"
Cohesion: 0.10
Nodes (21): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Hook pre-commit scripts/git-hooks/pre-commit, Secrets (depot PUBLIC, git-crypt), Conception du squelette du fork ESPresense, Action compile (rejoue build.sh avec FORK_DEFS), Action flash (cable puis voie URL de mise a jour), Action sauvegarde (GET /wifi/*, /json/template, secrets remplaces) (+13 more)

### Community 28 - "sauvegarde.py"
Cohesion: 0.14
Nodes (8): Cenv, lire_cenv(), trouver_cenv(), nom_sauvegarde(), purger(), sauvegarder(), ecrit(), TestCenv

### Community 29 - "idf.py"
Cohesion: 0.13
Nodes (10): commande_build(), compiler(), environnement_idf(), fork_defs(), garder_variable(), idf_py(), python_idf(), sans_msys() (+2 more)

### Community 30 - "permissions"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 31 - "SettingSpec"
Cohesion: 0.08
Nodes (26): pinFieldsOf(), checkPins(), parseTemplate(), PinFields, pinProblem(), PinRules, adc1, exists (+18 more)

### Community 32 - "string()"
Cohesion: 0.12
Nodes (20): bracketed(), Credentials, given, pass, url, user, fromParts(), isUrl() (+12 more)

### Community 33 - "devices/+page.svelte"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 34 - "test_migration.cpp"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 35 - "test_ksensor.cpp"
Cohesion: 0.18
Nodes (23): acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16(), assertAcceleration(), assertEmpty() (+15 more)

### Community 36 - "LED"
Cohesion: 0.12
Nodes (12): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+4 more)

### Community 37 - "TestRegle"
Cohesion: 0.11
Nodes (8): FauxModule, do_GET(), do_POST(), repondre(), TestRegle, f(), creer(), TestSauvegarde

### Community 38 - "test_ahtx0.cpp"
Cohesion: 0.09
Nodes (17): busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration(), sendSensorDiscovery() (+9 more)

### Community 39 - "Battery.cpp"
Cohesion: 0.12
Nodes (16): adcMilliVolts(), enabled(), Gauge, AXP192, BQ27220, leadAcidPercent(), liIonPercent(), refresh() (+8 more)

### Community 40 - "steps"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 41 - "with"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 42 - "Logger.cpp"
Cohesion: 0.11
Nodes (7): close, runUpdate(), task(), Logger, loggerVprintf(), tcpTask(), tcpWrite()

### Community 43 - "millis()"
Cohesion: 0.10
Nodes (17): cmd(), Loop(), SerialReport(), Setup(), Command(), Loop(), readFrame(), SendDiscovery() (+9 more)

### Community 44 - ".github/release-drafter.yml"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 45 - "with"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 46 - "cpp.ts"
Cohesion: 0.12
Nodes (21): vite, vite@^8.0.16, Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats (+13 more)

### Community 47 - "hardware/+page.svelte"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 48 - "steps"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 49 - "find.ts"
Cohesion: 0.16
Nodes (21): advance(), onFindKey(), startFind(), tagFingerprint(), Device, unstableId(), Candidate, FOLLOW (+13 more)

### Community 50 - "DataTable.svelte"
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

### Community 51 - "Advert"
Cohesion: 0.09
Nodes (9): addrEq(), Advert, addr, data, eventType, len, rssi, svcDataWidth() (+1 more)

### Community 52 - "Network.cpp"
Cohesion: 0.09
Nodes (3): bssid(), hostname(), macAddress()

### Community 53 - "flawfinder"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 54 - "Addressable"
Cohesion: 0.13
Nodes (8): Addressable, Addressable::Addressable(), cnt, pin, strip, type, getStripConfig(), scale()

### Community 55 - "main/mqtt.h"
Cohesion: 0.15
Nodes (12): command(), crc(), decode(), Loop(), readWords(), Request, Poll, ReadMeasurement (+4 more)

### Community 56 - "steps"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 57 - "Param"
Cohesion: 0.14
Nodes (12): Param, board, init, max, min, name, onDisk, options (+4 more)

### Community 58 - "stores.ts"
Cohesion: 0.16
Nodes (18): options, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, okJson(), PaletteState (+10 more)

### Community 59 - "check_stack_allocations.py"
Cohesion: 0.16
Nodes (8): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size()

### Community 60 - "espota.py"
Cohesion: 0.15
Nodes (9): git(), main(), proteges(), valeurs_connues(), main(), parse_args(), serve(), update_progress() (+1 more)

### Community 61 - "sendSensorDiscovery()"
Cohesion: 0.11
Nodes (14): SendDiscovery(), SendDiscovery(), SendDiscovery(), SendDiscovery(), Command(), Loop(), readTemp(), SendDiscovery() (+6 more)

### Community 62 - "Updater.cpp"
Cohesion: 0.15
Nodes (10): checkForUpdates(), firmwareUpdate(), getFirmwareUrl(), getVersionMarker(), giveUp(), headEvent(), SendOnline(), Setup() (+2 more)

### Community 63 - "steps"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 64 - "test_ibeacon.cpp"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 65 - "util.h"
Cohesion: 0.12
Nodes (8): FreeDeleter, mallocArray(), MallocPtr, PinMode, INPUT, INPUT_PULLDOWN, INPUT_PULLUP, OUTPUT

### Community 66 - "TemplateImport.svelte"
Cohesion: 0.16
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 67 - "steps"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 68 - "env"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 69 - "test_heap_watchdog.cpp"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 70 - "@playwright/test"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 71 - ".github/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 72 - "workflows/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 73 - "stack-usage.yml"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 74 - "Client"
Cohesion: 0.19
Nodes (7): addrStr(), Client, conn, StopScan(), waitPending(), requestData(), requestData()

### Community 75 - "LEDs.cpp"
Cohesion: 0.21
Nodes (13): Command(), Connected(), ConnectToWifi(), Count(), Counting(), indexOf(), Motion(), newLed() (+5 more)

### Community 76 - "TESTING.md (CI gates, host tests, HIL, c"
Cohesion: 0.21
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker), Per-board offsets live in templates, measured against a reference board (+7 more)

### Community 77 - "with"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 78 - "cleanup"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 79 - "SinglePWM.cpp"
Cohesion: 0.18
Nodes (5): SinglePWM, inited, inverted, pin, SinglePWM::SinglePWM()

### Community 80 - "SHT.cpp"
Cohesion: 0.20
Nodes (14): cmd16(), crc8(), detectSHT3x(), detectSHT4x(), Kind, NONE, SHT3X, SHT4X (+6 more)

### Community 81 - "Command /commite (fork commit and push r"
Cohesion: 0.20
Nodes (14): Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent preparateur-push (pre-push verdict, read-only), Pre-push checks on origin/master..HEAD range (secrets, forbidden files, upstream files), Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /commite (fork commit and push rules) (+6 more)

### Community 82 - "vector"
Cohesion: 0.20
Nodes (9): put(), migrateI2cBus(), migrateMqttUrl(), migrateSettings(), MigrationDefaults, legacyRxAdjRssi, v4I2cScl, v4I2cSda (+1 more)

### Community 83 - "PowerMonitor.cpp"
Cohesion: 0.19
Nodes (9): applySel(), attach(), ConnectToWifi(), Loop(), pubValue(), readCse(), SendDiscovery(), Setup() (+1 more)

### Community 84 - "parseBleSensorServiceData()"
Cohesion: 0.25
Nodes (12): parseBleSensorServiceData(), assertEmpty(), test_alternate_encodings_and_first_channel(), test_documented_v1_example(), test_documented_v2_example(), test_mixed_v2_objects(), test_rejects_bad_v1_and_encrypted_service(), test_rejects_bad_v2_without_partial_readings() (+4 more)

### Community 85 - "Memory : idees deja essayees (heap)"
Cohesion: 0.17
Nodes (13): Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN, Non teste : tampons RX statiques 6 vers 4 (3,2 Ko), Vrais transitoires de heap : tampons d'envoi lwIP et mbedTLS (~17 Ko), Etude : Berry dans ESPresense (+5 more)

### Community 86 - ".setId()"
Cohesion: 0.25
Nodes (4): hexStr(), beaconUuid(), queryBackoffMs(), startsWith()

### Community 87 - "updates"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 88 - "toStr()"
Cohesion: 0.20
Nodes (14): Command(), SerialReport(), SerialReport(), onMqttMessage(), setMqttUrl(), exists(), floating(), path() (+6 more)

### Community 89 - "parseBleSensorManufacturerData()"
Cohesion: 0.29
Nodes (10): parseBleSensorManufacturerData(), assertEmpty(), test_dispatch_and_missing_fields(), test_invalid_fields_reject_entire_frame(), test_ksensor_axes_and_system_percentage_dispatch(), test_ksensor_dispatch_preserves_eddystone_frames(), test_new_advertisements_do_not_reuse_previous_readings(), test_truncated_frames_never_return_partial_readings() (+2 more)

### Community 90 - "defaults.h"
Cohesion: 0.16
Nodes (7): ConnectToWifi(), GetRole(), indexOf(), Role, Button, Motion, Switch

### Community 91 - "ControlType"
Cohesion: 0.14
Nodes (9): ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status, SendDiscovery() (+1 more)

### Community 92 - "test_tele_json.cpp"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 93 - "Reprises des depots voisins (Tasmota, WL"
Cohesion: 0.20
Nodes (14): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils, Nommage des envs et modules Tasmota et WLED (+6 more)

### Community 94 - "AGENTS.md (repo guidelines for agents)"
Cohesion: 0.19
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction) (+2 more)

### Community 95 - "BUILDING.md (ESP-IDF build, UI, releases"
Cohesion: 0.21
Nodes (12): BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector), components/utils CMakeLists.txt (ESP-IDF component), string_utils.cpp (utils component source) (+4 more)

### Community 96 - "Enrollment.cpp"
Cohesion: 0.22
Nodes (9): beaconMajor(), beaconMinor(), Command(), Loop(), onConnect(), SendDiscovery(), Setup(), sendConfig() (+1 more)

### Community 97 - "network/+page.svelte"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 98 - "Agent diagnostic-synchro-fork (read-only"
Cohesion: 0.18
Nodes (11): Agent analyste-journaux-build (read-only build log analyst), Frequent ESP-IDF build/flash failure causes catalogue, Agent local memory (memory: local, facts with proof, no secrets), Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master, Rule: npm run build in ui/ regenerates main/ui_*.h, Web UI build (npm run build, Node 22+, committed ui_*.h headers) (+3 more)

### Community 99 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 100 - "FingerprintLease"
Cohesion: 0.26
Nodes (10): AcquireNext(), acquireSlot(), findByAddress(), FingerprintLease, fingerprint, slot, GetFingerprint(), getFingerprintInternal() (+2 more)

### Community 101 - "unity"
Cohesion: 0.20
Nodes (5): nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once(), two_sample_example()

### Community 102 - "benchmark_rssi.py"
Cohesion: 0.29
Nodes (4): build_filters(), calibration(), evaluate(), traces()

### Community 103 - "test_cse7766.cpp"
Cohesion: 0.33
Nodes (7): cse24(), cseDecode(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 104 - "AXP192.cpp"
Cohesion: 0.31
Nodes (7): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte()

### Community 105 - "Input"
Cohesion: 0.18
Nodes (10): Input, index, inverted, last, lastMillis, name, pin, pull (+2 more)

### Community 108 - "scripts"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 109 - "Regles de l'amont (AGENTS.md)"
Cohesion: 0.20
Nodes (7): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Binaire sous 1920 Ko (app0/app1 0x1E0000), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), FORK_DEFS et cache CMake (-DFORK_DEFS= pour les retirer)

### Community 110 - "bug_report.yml"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 111 - "BME280.cpp"
Cohesion: 0.31
Nodes (8): compensateH(), compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 112 - "BMP180.cpp"
Cohesion: 0.31
Nodes (8): computeB5(), Loop(), readCalibration(), readRawPressure(), readRawTemperature(), readSensor(), SerialReport(), Setup()

### Community 113 - "parseTeltonikaEye()"
Cohesion: 0.31
Nodes (7): parseTeltonikaEye(), test_battery_only(), test_low_battery_without_voltage(), test_negative_temperature(), test_rejects_other_frames(), test_truncated_field_is_not_read(), test_wiki_example_all_sensors()

### Community 114 - "PinSelect.svelte"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 115 - "test_rssi_ref.cpp"
Cohesion: 0.25
Nodes (3): eddystone1mRssi(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference()

### Community 116 - "string_utils.cpp"
Cohesion: 0.33
Nodes (7): hexStrRev(), kebabify(), lower(), ltrim(), normalizeWordSeparators(), prefixExists(), rtrim()

### Community 117 - "test_native_ble_axis_disabled/test_main."
Cohesion: 0.22
Nodes (4): HasAxes, HasAxes<T, std::void_t<decltype(T::accelX)>>, test_legacy_axes_do_not_prevent_voltage_temperature(), test_v2_axes_and_battery_metadata()

### Community 118 - "feature_request.yml"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 119 - "ble_uuid_any_t"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 120 - "Pending"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 122 - "BleFingerprintCollection.cpp"
Cohesion: 0.36
Nodes (6): CleanupOldFingerprints(), findAvailableSlot(), findEmptySlot(), findEvictionSlot(), removeSlot(), Size()

### Community 123 - "DeviceConfig"
Cohesion: 0.22
Nodes (8): DeviceConfig, alias, allowConnect, calRssi, id, name, FindDeviceConfig(), FindDeviceConfigByAlias()

### Community 124 - "BMP280.cpp"
Cohesion: 0.33
Nodes (7): compensateP(), compensateT(), Loop(), readCalibration(), SendDiscovery(), Setup(), takeForcedMeasurement()

### Community 125 - "getHandler()"
Cohesion: 0.53
Nodes (7): find(), formValue(), getHandler(), postHandler(), sendJson(), sendText(), uriPath()

### Community 126 - "TSL2561.cpp"
Cohesion: 0.39
Nodes (7): calculateLux(), Loop(), readChannels(), readLuminosity(), readWord(), setGain(), Setup()

### Community 127 - "Etiquettes QR des modules"
Cohesion: 0.22
Nodes (9): Etiquettes QR de Tasmota (seuils de lisibilite), Configurateur d'environnement, A1 Formulaire a volets pour le .cenv, A2 Ecriture du .cenv avec differentiel, Etiquettes QR des modules, A1 Firmware : define QR_TEXTE et page UI, A2 Outil d'impression des etiquettes, ui/src/app.html (gabarit SvelteKit) (+1 more)

### Community 129 - "vitest"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 130 - "Tests Playwright de l'UI ESPresense (REA"
Cohesion: 0.31
Nodes (8): Cles localStorage theme et darkMode, Script inline d'initialisation du theme clair/sombre, Tests Playwright de l'UI ESPresense (README), Couverture actuelle et TODO (Settings, navigation, mode sombre, WebSocket), data-table.spec.ts : composant DataTable (tri, filtre, lignes, etats vides), hardware.spec.ts : page Hardware (formulaire, sauvegarde, redemarrage, erreurs), Endpoints API mockes : /wifi/hardware, /wifi/extras, /json, /json/devices, /json/configs, /restart, /ws, Playwright (outil de tests de bout en bout)

### Community 131 - "Compiler et flasher ESPresense sous Wind"
Cohesion: 0.29
Nodes (8): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine, Mesures du premier build esp32s3 (36 min, 1 551 264 octets), Piege : sdkconfig deja present masque sdkconfig.defaults*

### Community 132 - "Config()"
Cohesion: 0.25
Nodes (8): hextob(), hextostr(), Config(), configureSlots(), ConnectToWifi(), removeConfig(), clampRssi(), rssi_settings_clamp_instead_of_wrapping()

### Community 133 - "Approche 3 retenue : Improv pour le Wi-F"
Cohesion: 0.25
Nodes (6): Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Action wifi (Improv sur le port), Provisionnement Wi-Fi par Improv serie (SerialImprov.cpp), Reglages en SPIFFS, un fichier par cle (Settings.cpp), Flasher par cable (idf.py flash, esptool erase-flash), Log serie sans redemarrage (DTR et RTS bas, tools/serial_log.py)

### Community 134 - "AHTX0.cpp"
Cohesion: 0.43
Nodes (6): Loop(), readSensor(), SerialReport(), Setup(), status(), waitIdle()

### Community 135 - "SpiEthBoard"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 136 - "Phase"
Cohesion: 0.25
Nodes (8): Phase, Busy, Disabled, Idle, MeasurementReply, ReadyReply, Sample, Starting

### Community 137 - "SensirionSCD4x.cpp"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 138 - "SensirionSGP30.cpp"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 139 - "SettingType"
Cohesion: 0.25
Nodes (8): SettingType, Bool, Dropdown, Float, Int, Json, Password, String

### Community 140 - "Format des plans suivis (tasks/plans)"
Cohesion: 0.36
Nodes (8): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan

### Community 141 - "MockWebSocket"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 142 - "connect()"
Cohesion: 0.29
Nodes (5): connect(), ethHasIp(), onEth(), onWifi(), waitForIp()

### Community 143 - "auto_assign.yml"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 144 - "stale.yml"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 145 - "BleFingerprint"
Cohesion: 0.29
Nodes (6): Close(), Count(), findById(), FingerprintSlot, fingerprint, refs

### Community 146 - "parseGoveeH5105()"
Cohesion: 0.38
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 147 - "dependencies"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 148 - "EthBoard"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 149 - "Journaux des modules vers le serveur sys"
Cohesion: 0.29
Nodes (6): ACL du broker : espresense/# absent des droits des cartes, Topics MQTT publies par un module ESPresense, Syslog Tasmota et miroir TCP 6053 d'ESPresense, Journaux des modules vers le serveur syslog, A1 Relais TCP 6053 vers syslog UDP, A2 Recepteur syslog

### Community 150 - "Support tiers (Tier 1, Tier 2, help want"
Cohesion: 0.29
Nodes (7): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S3 Tier 1, Support tiers (Tier 1, Tier 2, help wanted, not on roadmap)

### Community 151 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 152 - "hardware.spec.ts"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 153 - "BleFingerprint::report() adaptive interv"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 154 - "deleteConfig()"
Cohesion: 0.33
Nodes (6): addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, deleteConfig()

### Community 155 - "ipToStr()"
Cohesion: 0.40
Nodes (4): dnsIP(), ipToStr(), localIP(), portal()

### Community 156 - "Color"
Cohesion: 0.40
Nodes (5): Color, blue, green, red, white

### Community 157 - "Outil de partitions"
Cohesion: 0.50
Nodes (5): Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Outil de partitions, A1 Import de l'outil de partitions de Tasmota

### Community 161 - "Commits et push (francais sans accents, "
Cohesion: 0.50
Nodes (3): Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent preparateur-push

### Community 162 - "initEthernet()"
Cohesion: 0.67
Nodes (3): initEthernet(), installRmii(), installSpiEth()

### Community 163 - "FUNDING.yml"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 164 - "docs_ref"
Cohesion: 0.50
Nodes (4): default, description, required, docs_ref

### Community 165 - "main/CMakeLists.txt (composant main)"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to

## Knowledge Gaps
- **304 isolated node(s):** `count`, `estimate`, `head`, `lastRateCheck`, `MAX_READINGS` (+299 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1246 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Conception du squelette du fork ESPresense` connect `Conception du squelette du fork ESPresen` to `Plan outil-module (sauvegarde, compilati`, `Approche 3 retenue : Improv pour le Wi-F`, `Regles de l'amont (AGENTS.md)`, `Memory : idees deja essayees (heap)`, `Journaux des modules vers le serveur sys`, `Outil de partitions`, `Etiquettes QR des modules`?**
  _High betweenness centrality (0.275) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `count`, `estimate`, `head` to the rest of the system?**
  _304 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Plan outil-module (sauvegarde, compilati` be split into smaller, more focused modules?**
  _Cohesion score 0.06383619391749473 - nodes in this community are weakly interconnected._
- **Why does `Memory : idees deja essayees (heap)` connect `Memory : idees deja essayees (heap)` to `util.h`, `HttpWebServer.cpp`, `BleFingerprint.cpp`, `Settings.cpp`, `mqtt.cpp`?**
  _High betweenness centrality (0.234) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Param` (e.g. with `getHandler()` and `postHandler()`) actually correct?**
  _`Param` has 2 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._