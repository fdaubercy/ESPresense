# Graph Report - ESPresense-1  (2026-12-14)

## Corpus Check
- 285 files · ~143,326 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2930 nodes · 5375 edges · 168 communities (145 shown, 23 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 536 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Décodage capteurs BLE
- Filtres RSSI (composants)
- Découverte MQTT et horodatage
- Empreintes BLE
- Système et OTA ESP-IDF
- BleFingerprintCollection.cpp
- Serveur HTTP du module
- UI palette de commandes
- CI build de l'UI
- Pile BLE NimBLE
- CI build firmware
- UI dépendances de build
- 2026-12-13-squelette-depot-design.md
- Réglages SPIFFS et GPIO
- Bus I2C
- UI coquille Svelte
- Entrées GPIO et boutons
- HIL CrowCI
- Paquets Improv série
- Provisionnement Improv série
- BleFingerprint.h
- Écran
- Tests AHTX0
- Batterie et ADC
- CI Claude
- UI enrôlement
- Partitions et tests hôte
- Capteur SCD30
- Suivi des plans du fork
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
- DHT.cpp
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
- Découverte MQTT et horodatage
- test_ibeacon.cpp
- JSON HTTP et capteur AHTX0
- Utilitaires chaînes et en-têtes
- ha-discovery.yml
- find.ts
- TemplateImport.svelte
- Sorties et logique de sortie
- CMakeLists.txt
- test_rssi_ref.cpp
- ast-grep.yml
- auto-assign.yml
- AHTX0.cpp
- test_heap_watchdog.cpp
- wifi-network.spec.ts
- BLE GAP et UUID
- SettingsTemplate.h
- pr-labeler.yml
- pr-labeler.yml
- stack-usage.yml
- Inputs.cpp
- README.md
- Suivi des plans du fork
- DataTable.svelte
- Suivi des plans du fork
- RSSI_CALIBRATION.md
- 2026-12-13-squelette-depot-design.md
- DS18B20Sensor.cpp
- dispatch.yml
- ui-build-cleanup.yml
- Secrets et commits du fork
- Partitions et tests hôte
- SinglePWM.h
- Ble.h
- memory.md
- dependabot.yml
- SHT.cpp
- test_tele_json.cpp
- outil-module.md
- AGENTS.md
- benchmark_rssi.py
- BUILDING.md
- package.json
- +page.svelte
- BUILDING.md
- unguarded-xsemaphoretake.yml
- REPRISES_DEPOTS_VOISINS.md
- SettingsTemplate.h
- REPRISES_DEPOTS_VOISINS.md
- README.md
- test_cse7766.cpp
- test_scan.py
- package.json
- bug_report.yml
- Réglages SPIFFS et GPIO
- AXP192.cpp
- BME280.cpp
- BMP180.cpp
- BMP280.cpp
- BLE GAP et UUID
- PinSelect.svelte
- feature_request.yml
- espota.py
- Ble.cpp
- Ble.cpp
- URL MQTT et rapports
- Settings.cpp
- Entrées GPIO et boutons
- README.md
- Communauté 119
- LED.h
- Network.cpp
- SensirionSCD4x.cpp
- SensirionSGP30.cpp
- SettingsTemplate.h
- package.json
- _FORMAT.md
- device-enrollment.spec.ts
- serial_log.py
- scan.py
- Network.cpp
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
- LED.h
- Network.cpp
- serial_log.py
- test_settings_template.cpp
- command-palette.spec.ts
- Ble.cpp
- Network.cpp
- FUNDING.yml
- CMakeLists.txt
- test_settings_template.cpp
- agent.sh
- build.sh
- flash.sh
- Network.cpp
- SettingsTemplate.h
- +layout.ts
- index_plans_edition.sh
- rappel_apres_compactage.sh
- verifie_synchro_fork.sh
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
8. `Conception du squelette du fork ESPresense` - 31 edges
9. `AdaptivePercentileRSSI` - 30 edges
10. `pub()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Frequent ESP-IDF build/flash failure causes catalogue` --semantically_similar_to--> `HIL exit codes (crash, boot timeout, no scan results, heap drop)`  [INFERRED] [semantically similar]
  .claude/agents/analyste-journaux-build.md → TESTING.md
- `A2 Secrets et masquage (commun/secrets.py)` --semantically_similar_to--> `Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac)`  [INFERRED] [semantically similar]
  tasks/plans/outil-module.md → outils_docs/connaissances/REPRISES_DEPOTS_VOISINS.md
- `A3 Dialogue HTTP avec le module (commun/module_http.py)` --semantically_similar_to--> `Endpoints API mockes : /wifi/hardware, /wifi/extras, /json, /json/devices, /json/configs, /restart, /ws`  [INFERRED] [semantically similar]
  tasks/plans/outil-module.md → ui/tests/README.md
- `Memory : idees deja essayees (heap)` --semantically_similar_to--> `Lecons du depot ESPresense`  [INFERRED] [semantically similar]
  specs/memory.md → tasks/lessons.md
- `Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9` --shares_data_with--> `Plan module-cuisine : module ESPresense de la cuisine (rdc)`  [INFERRED]
  outils_docs/materiel/README.md → tasks/plans/module-cuisine.md

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Fork commit and push gate (commite, controleur-secrets, verificateur-plans, preparateur-push)** — _claude_commands_commite, _claude_agents_controleur_secrets, _claude_agents_verificateur_plans, _claude_agents_preparateur_push [EXTRACTED 1.00]
- **Cycle de deploiement d'un module depuis son .cenv** — docs_superpowers_specs_2026_12_13_squelette_depot_design_action_compile, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_flash, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_wifi, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_regle, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_sauvegarde [EXTRACTED 1.00]
- **Plans suivis selon le format de tasks/plans et son index** — tasks_plans__format, tasks_readme, tasks_plans_annuaire, tasks_plans_berry_etude, tasks_plans_configurateur_env, tasks_plans_contributions_amont, tasks_plans_etiquettes_qr, tasks_plans_module_cuisine, tasks_plans_outil_module, tasks_plans_partitions, tasks_plans_socle_depot, tasks_plans_syslog [EXTRACTED 1.00]
- **Premier deploiement d'un module : sauvegarde, compile, flash, wifi, regle** — tasks_plans_outil_module_a5, tasks_plans_outil_module_a4, tasks_plans_outil_module_a6, tasks_plans_outil_module_a7, tasks_plans_outil_module_a8, tasks_plans_module_cuisine_a3 [EXTRACTED 1.00]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret, tasks_plans_socle_depot_a2 [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]

## Communities (168 total, 23 thin omitted)

### Community 0 - "Décodage capteurs BLE"
Cohesion: 0.05
Nodes (56): parseBleSensorManufacturerData(), parseBleSensorServiceData(), acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16() (+48 more)

### Community 1 - "Filtres RSSI (composants)"
Cohesion: 0.06
Nodes (42): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+34 more)

### Community 2 - "Découverte MQTT et horodatage"
Cohesion: 0.06
Nodes (41): slugify(), default, description, required, docs_ref, inputs, SendDiscovery(), getBuildTimestamp() (+33 more)

### Community 3 - "Empreintes BLE"
Cohesion: 0.03
Nodes (41): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+33 more)

### Community 4 - "Système et OTA ESP-IDF"
Cohesion: 0.05
Nodes (16): close, runUpdate(), task(), Logger, loggerVprintf(), tcpTask(), tcpWrite(), checkForUpdates() (+8 more)

### Community 5 - "BleFingerprintCollection.cpp"
Cohesion: 0.06
Nodes (44): AcquireNext(), acquireSlot(), addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, CleanupOldFingerprints() (+36 more)

### Community 6 - "Serveur HTTP du module"
Cohesion: 0.10
Nodes (34): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+26 more)

### Community 7 - "UI palette de commandes"
Cohesion: 0.06
Nodes (43): active, activeKey, back(), close(), configList, configsReady, current, deviceList (+35 more)

### Community 8 - "CI build de l'UI"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 9 - "Pile BLE NimBLE"
Cohesion: 0.05
Nodes (12): AdvertCallback, AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, Callbacks, Init() (+4 more)

### Community 10 - "CI build firmware"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 11 - "UI dépendances de build"
Cohesion: 0.07
Nodes (36): chalk, change-case, @gfx/zopfli, jsdom, nodemon, postcss, @skeletonlabs/skeleton, @skeletonlabs/skeleton-svelte (+28 more)

### Community 12 - "2026-12-13-squelette-depot-design.md"
Cohesion: 0.10
Nodes (26): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Conception du squelette du fork ESPresense, Arborescence du fork (modules/, outils_espresense/, outils_docs/, secrets/, tasks/), Buts du squelette (module depuis un seul .cenv, synchro amont, aucun secret), Compte MQTT espresense a creer sur le broker, Fichier .cenv (INI : [module], [compilation], [reglages], [wifi]), FIRMWARE sert a l'URL de mise a jour automatique (Updater.cpp) (+18 more)

### Community 13 - "Réglages SPIFFS et GPIO"
Cohesion: 0.09
Nodes (28): Command(), ConnectToWifi(), clampRssi(), add(), checkbox(), dropdown(), Endpoint, name (+20 more)

### Community 14 - "Bus I2C"
Cohesion: 0.12
Nodes (30): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+22 more)

### Community 15 - "UI coquille Svelte"
Cohesion: 0.09
Nodes (19): svelte, options, displayIcon, IconDef, icons, name, props, Item (+11 more)

### Community 16 - "Entrées GPIO et boutons"
Cohesion: 0.07
Nodes (17): requestData(), applySel(), attach(), Loop(), pubValue(), readCse(), SendDiscovery(), Setup() (+9 more)

### Community 17 - "HIL CrowCI"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 18 - "Paquets Improv série"
Cohesion: 0.14
Nodes (25): AppendChecksum(), BuildInfoResponse(), BuildRPCResponse(), BuildStateResponse(), DecodeWifiCredentials(), PacketBuffer, data, size (+17 more)

### Community 19 - "Provisionnement Improv série"
Cohesion: 0.09
Nodes (24): handleImprovPacket(), ImprovPacketByte, Length, PacketType, RPC_CommandType, Version, ImprovPacketType, Current_State (+16 more)

### Community 20 - "BleFingerprint.h"
Cohesion: 0.13
Nodes (8): hexStr(), lower(), prefixExists(), beaconUuid(), ble_ll_resolv_rpa(), BleFingerprint::BleFingerprint(), bt_encrypt_be(), queryBackoffMs()

### Community 21 - "Écran"
Cohesion: 0.11
Nodes (13): Display, Added(), Close(), Command(), Connected(), Counting(), Input(), Left() (+5 more)

### Community 22 - "Tests AHTX0"
Cohesion: 0.08
Nodes (18): toStr(), busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration() (+10 more)

### Community 23 - "Batterie et ADC"
Cohesion: 0.10
Nodes (16): adcMilliVolts(), enabled(), Gauge, AXP192, BQ27220, leadAcidPercent(), liIonPercent(), refresh() (+8 more)

### Community 24 - "CI Claude"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 25 - "UI enrôlement"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 26 - "Partitions et tests hôte"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 27 - "Capteur SCD30"
Cohesion: 0.10
Nodes (21): command(), crc(), decode(), Loop(), Phase, Busy, Disabled, Idle (+13 more)

### Community 28 - "Suivi des plans du fork"
Cohesion: 0.13
Nodes (19): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+11 more)

### Community 29 - "HIL verbeux"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 30 - "CI lien alpha des PR"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 31 - "LEDs"
Cohesion: 0.12
Nodes (12): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+4 more)

### Community 32 - "Sorties et logique de sortie"
Cohesion: 0.11
Nodes (18): ConnectToWifi(), live(), Loop(), Output, fixed, index, input, inverted (+10 more)

### Community 33 - "Release drafter"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 34 - "CI revue Claude"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 35 - "UI stores et thème"
Cohesion: 0.12
Nodes (22): Column, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, okJson(), PaletteState (+14 more)

### Community 36 - "+page.svelte"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 37 - "URL MQTT et rapports"
Cohesion: 0.18
Nodes (23): hexStrRev(), hextob(), hextostr(), kebabify(), ltrim(), normalizeWordSeparators(), rtrim(), bracketed() (+15 more)

### Community 38 - "release-drafter.yml"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 39 - "DHT.cpp"
Cohesion: 0.11
Nodes (9): Command(), Loop(), readFrame(), waitLevel(), SendDiscovery(), SerialReport(), ConnectToWifi(), indexOf() (+1 more)

### Community 40 - "Settings.cpp"
Cohesion: 0.12
Nodes (14): Param, board, init, max, min, name, onDisk, options (+6 more)

### Community 41 - "test_settings_template.cpp"
Cohesion: 0.18
Nodes (21): parse(), registry(), test_chip_is_exact_lowercase_name(), test_chip_mismatch_rejected(), test_chip_optional_without_pins(), test_dropdown_index_range_enforced(), test_ethernet_board_template(), test_float_range_enforced() (+13 more)

### Community 42 - "Ble.h"
Cohesion: 0.09
Nodes (9): addrEq(), Advert, addr, data, eventType, len, rssi, svcDataWidth() (+1 more)

### Community 43 - "LEDs.cpp"
Cohesion: 0.15
Nodes (15): Command(), Connected(), ConnectToWifi(), Count(), Counting(), indexOf(), Motion(), newLed() (+7 more)

### Community 44 - "cpp.ts"
Cohesion: 0.13
Nodes (20): mime, mime@^4.1.2, Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats (+12 more)

### Community 45 - "flawfinder-analysis.yml"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 46 - "Addressable.h"
Cohesion: 0.13
Nodes (8): Addressable, Addressable::Addressable(), cnt, pin, strip, type, getStripConfig(), scale()

### Community 47 - "check_stack_allocations.py"
Cohesion: 0.15
Nodes (8): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size()

### Community 48 - "Network.cpp"
Cohesion: 0.10
Nodes (3): bssid(), hostname(), macAddress()

### Community 49 - "ui-tests.yml"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 50 - "Découverte MQTT et horodatage"
Cohesion: 0.13
Nodes (18): cmd(), Loop(), Setup(), Loop(), Loop(), Setup(), Loop(), SendOnline() (+10 more)

### Community 51 - "test_ibeacon.cpp"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 53 - "Utilitaires chaînes et en-têtes"
Cohesion: 0.14
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 54 - "ha-discovery.yml"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 55 - "find.ts"
Cohesion: 0.20
Nodes (18): advance(), startFind(), Device, unstableId(), Candidate, FOLLOW, follows(), MIN_HOLD_MS (+10 more)

### Community 56 - "TemplateImport.svelte"
Cohesion: 0.15
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 57 - "Sorties et logique de sortie"
Cohesion: 0.15
Nodes (14): outputLevel(), outputParsePayload(), OutputPowerOn, Off, On, Restore, outputPowerOnState(), Command() (+6 more)

### Community 58 - "CMakeLists.txt"
Cohesion: 0.15
Nodes (12): Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent diagnostic-synchro-fork, Hook pre-commit scripts/git-hooks/pre-commit, Agent preparateur-push, Secrets (depot PUBLIC, git-crypt), Synchro du fork (hook verifie_synchro_fork.sh), Reference @secret:<nom> vers secrets/valeurs.ini (+4 more)

### Community 59 - "test_rssi_ref.cpp"
Cohesion: 0.14
Nodes (7): eddystone1mRssi(), nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference()

### Community 60 - "ast-grep.yml"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 61 - "auto-assign.yml"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 62 - "AHTX0.cpp"
Cohesion: 0.14
Nodes (16): Loop(), readSensor(), SendDiscovery(), SerialReport(), Setup(), status(), waitIdle(), SendDiscovery() (+8 more)

### Community 63 - "test_heap_watchdog.cpp"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 64 - "wifi-network.spec.ts"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 65 - "BLE GAP et UUID"
Cohesion: 0.15
Nodes (3): uuidEq(), BleFingerprint, getNowMs()

### Community 66 - "SettingsTemplate.h"
Cohesion: 0.18
Nodes (12): checkPins(), parseTemplate(), pinProblem(), PinRules, adc1, exists, output, reserved (+4 more)

### Community 67 - "pr-labeler.yml"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 68 - "pr-labeler.yml"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 69 - "stack-usage.yml"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 70 - "Inputs.cpp"
Cohesion: 0.12
Nodes (15): GetRole(), Input, index, inverted, last, lastMillis, name, pin (+7 more)

### Community 71 - "README.md"
Cohesion: 0.12
Nodes (16): ACL du broker : espresense/# absent des droits des cartes, Etiquettes QR de Tasmota (seuils de lisibilite), Topics MQTT publies par un module ESPresense, Syslog Tasmota et miroir TCP 6053 d'ESPresense, Annuaire des outils (port 7610), A1 Noyau : registre, presence, lancement, port 7610, A2 Outil de module : tuile et boutons des cinq actions, A3 Bancs du registre, du lanceur et de la securite (+8 more)

### Community 72 - "Suivi des plans du fork"
Cohesion: 0.13
Nodes (12): ensureDevServer(), extras, freePort(), hardware, network, OUT, pins, SHOTS (+4 more)

### Community 73 - "DataTable.svelte"
Cohesion: 0.12
Nodes (11): {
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
    }, filteredRows, filterOptions, handleRowClick(), isInteractiveTarget(), lastPropSortBy, Props, sortColumn (+3 more)

### Community 74 - "Suivi des plans du fork"
Cohesion: 0.27
Nodes (15): actionEnCours(), analyse(), barre(), cleEtape(), court(), decoupePreuve(), ecrisMeta(), enPlanSuivi() (+7 more)

### Community 75 - "RSSI_CALIBRATION.md"
Cohesion: 0.21
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker), Per-board offsets live in templates, measured against a reference board (+7 more)

### Community 76 - "2026-12-13-squelette-depot-design.md"
Cohesion: 0.17
Nodes (14): Action compile (rejoue build.sh avec FORK_DEFS), Action flash (cable puis voie URL de mise a jour), Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Action sauvegarde (GET /wifi/*, /json/template, secrets remplaces), Action wifi (Improv sur le port), Provisionnement Wi-Fi par Improv serie (SerialImprov.cpp), journal.md par module (une ligne par action, sans secret), GET/POST /json/template (?dry rend le diff) (+6 more)

### Community 77 - "DS18B20Sensor.cpp"
Cohesion: 0.15
Nodes (10): SerialReport(), SerialReport(), Command(), Loop(), readTemp(), SendDiscovery(), SerialReport(), SerialReport() (+2 more)

### Community 78 - "dispatch.yml"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 79 - "ui-build-cleanup.yml"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 80 - "Secrets et commits du fork"
Cohesion: 0.20
Nodes (14): Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent preparateur-push (pre-push verdict, read-only), Pre-push checks on origin/master..HEAD range (secrets, forbidden files, upstream files), Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /commite (fork commit and push rules) (+6 more)

### Community 81 - "Partitions et tests hôte"
Cohesion: 0.20
Nodes (9): put(), migrateI2cBus(), migrateMqttUrl(), migrateSettings(), MigrationDefaults, legacyRxAdjRssi, v4I2cScl, v4I2cSda (+1 more)

### Community 82 - "SinglePWM.h"
Cohesion: 0.18
Nodes (5): SinglePWM, inited, inverted, pin, SinglePWM::SinglePWM()

### Community 83 - "Ble.h"
Cohesion: 0.23
Nodes (6): addrStr(), Client, conn, StopScan(), waitPending(), requestData()

### Community 84 - "memory.md"
Cohesion: 0.17
Nodes (13): Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN, Non teste : tampons RX statiques 6 vers 4 (3,2 Ko), Vrais transitoires de heap : tampons d'envoi lwIP et mbedTLS (~17 Ko), Etude : Berry dans ESPresense (+5 more)

### Community 85 - "dependabot.yml"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 86 - "SHT.cpp"
Cohesion: 0.24
Nodes (12): cmd16(), crc8(), detectSHT3x(), detectSHT4x(), Kind, NONE, SHT3X, SHT4X (+4 more)

### Community 87 - "test_tele_json.cpp"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 88 - "outil-module.md"
Cohesion: 0.23
Nodes (13): Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Secrets : git-crypt, scan.py, hook pre-commit (modele serveurs-pi), guides_outils/module.md (guide de l'outil de module), Outil de module (sauvegarde, compilation, flash, Wi-Fi, reglages), A1 Lecture du .cenv (commun/cenv.py), A2 Secrets et masquage (commun/secrets.py), A3 Dialogue HTTP avec le module (commun/module_http.py), A4 Compilation (commun/idf.py) (+5 more)

### Community 89 - "AGENTS.md"
Cohesion: 0.19
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction) (+2 more)

### Community 90 - "benchmark_rssi.py"
Cohesion: 0.26
Nodes (4): build_filters(), calibration(), evaluate(), traces()

### Community 91 - "BUILDING.md"
Cohesion: 0.21
Nodes (12): BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector), components/utils CMakeLists.txt (ESP-IDF component), string_utils.cpp (utils component source) (+4 more)

### Community 92 - "package.json"
Cohesion: 0.15
Nodes (11): @rollup/plugin-strip, @sveltejs/adapter-static, @sveltejs/vite-plugin-svelte, @tailwindcss/vite, vite, @rollup/plugin-strip@^3.0.4, @sveltejs/adapter-static@^4.0.1, @sveltejs/vite-plugin-svelte@^7.3.3 (+3 more)

### Community 93 - "+page.svelte"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 94 - "BUILDING.md"
Cohesion: 0.18
Nodes (11): Agent analyste-journaux-build (read-only build log analyst), Frequent ESP-IDF build/flash failure causes catalogue, Agent local memory (memory: local, facts with proof, no secrets), Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master, Rule: npm run build in ui/ regenerates main/ui_*.h, Web UI build (npm run build, Node 22+, committed ui_*.h headers) (+3 more)

### Community 95 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 96 - "REPRISES_DEPOTS_VOISINS.md"
Cohesion: 0.24
Nodes (11): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Binaire sous 1920 Ko (app0/app1 0x1E0000), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine (+3 more)

### Community 97 - "SettingsTemplate.h"
Cohesion: 0.17
Nodes (12): PinUse, Analog, Input, None, Output, SettingSpec, max, min (+4 more)

### Community 98 - "REPRISES_DEPOTS_VOISINS.md"
Cohesion: 0.24
Nodes (12): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils, Nommage des envs et modules Tasmota et WLED, Organisation de la maison : codes de lieu et pieces (+4 more)

### Community 99 - "README.md"
Cohesion: 0.21
Nodes (11): A1 Firmware : define QR_TEXTE et page UI, ui/src/app.html (gabarit SvelteKit), Cles localStorage theme et darkMode, Placeholders %sveltekit.head%, %sveltekit.body%, %sveltekit.assets%, Script inline d'initialisation du theme clair/sombre, Tests Playwright de l'UI ESPresense (README), Couverture actuelle et TODO (Settings, navigation, mode sombre, WebSocket), data-table.spec.ts : composant DataTable (tri, filtre, lignes, etats vides) (+3 more)

### Community 100 - "test_cse7766.cpp"
Cohesion: 0.33
Nodes (7): cse24(), cseDecode(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 102 - "package.json"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 103 - "bug_report.yml"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 104 - "Réglages SPIFFS et GPIO"
Cohesion: 0.27
Nodes (5): apply(), findParam(), serializeBoard(), spec(), templatable()

### Community 105 - "AXP192.cpp"
Cohesion: 0.36
Nodes (7): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte()

### Community 106 - "BME280.cpp"
Cohesion: 0.31
Nodes (8): compensateH(), compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 107 - "BMP180.cpp"
Cohesion: 0.31
Nodes (8): computeB5(), Loop(), readCalibration(), readRawPressure(), readRawTemperature(), readSensor(), SerialReport(), Setup()

### Community 108 - "BMP280.cpp"
Cohesion: 0.29
Nodes (8): compensateP(), compensateT(), Loop(), readCalibration(), SendDiscovery(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 109 - "BLE GAP et UUID"
Cohesion: 0.29
Nodes (6): beaconMajor(), beaconMinor(), Command(), onConnect(), SendDiscovery(), Setup()

### Community 110 - "PinSelect.svelte"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 111 - "feature_request.yml"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 112 - "espota.py"
Cohesion: 0.31
Nodes (4): main(), parse_args(), serve(), update_progress()

### Community 113 - "Ble.cpp"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 114 - "Ble.cpp"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 115 - "URL MQTT et rapports"
Cohesion: 0.22
Nodes (3): QueryReport, id, payload

### Community 116 - "Settings.cpp"
Cohesion: 0.53
Nodes (7): find(), formValue(), getHandler(), postHandler(), sendJson(), sendText(), uriPath()

### Community 117 - "Entrées GPIO et boutons"
Cohesion: 0.39
Nodes (7): calculateLux(), Loop(), readChannels(), readLuminosity(), readWord(), setGain(), Setup()

### Community 118 - "README.md"
Cohesion: 0.25
Nodes (9): Aiguillage de la documentation du fork, BUILD_WINDOWS.md (compiler et flasher sous Windows), Regles de l'amont : AGENTS.md, BUILDING.md, TESTING.md, CONTRIBUTING.md, secrets/reseau-notes.md (adresses broker, syslog, Pi ; chiffre), Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Outil de partitions (+1 more)

### Community 119 - "Communauté 119"
Cohesion: 0.25
Nodes (4): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md)

### Community 120 - "LED.h"
Cohesion: 0.25
Nodes (7): ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status

### Community 121 - "Network.cpp"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 122 - "SensirionSCD4x.cpp"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 123 - "SensirionSGP30.cpp"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 124 - "SettingsTemplate.h"
Cohesion: 0.25
Nodes (8): SettingType, Bool, Dropdown, Float, Int, Json, Password, String

### Community 125 - "package.json"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 126 - "_FORMAT.md"
Cohesion: 0.36
Nodes (8): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan

### Community 127 - "device-enrollment.spec.ts"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 129 - "scan.py"
Cohesion: 0.52
Nodes (4): git(), main(), proteges(), valeurs_connues()

### Community 130 - "Network.cpp"
Cohesion: 0.29
Nodes (5): connect(), ethHasIp(), onEth(), onWifi(), waitForIp()

### Community 131 - "auto_assign.yml"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 132 - "stale.yml"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 133 - "BTHome.h"
Cohesion: 0.67
Nodes (5): integer(), measurement(), objectSize(), parseV1(), parseV2()

### Community 134 - "idf_component.yml"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 135 - "Mise à jour HTTPS OTA"
Cohesion: 0.43
Nodes (7): onMqttMessage(), setMqttUrl(), exists(), path(), remove(), spurt(), Command()

### Community 136 - "Network.cpp"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 137 - "PLATFORM_ROADMAP.md"
Cohesion: 0.29
Nodes (7): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S3 Tier 1, Support tiers (Tier 1, Tier 2, help wanted, not on roadmap)

### Community 138 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 139 - "hardware.spec.ts"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 140 - "adaptive_reporting_plan.md"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 141 - "LED.h"
Cohesion: 0.33
Nodes (5): Color, blue, green, red, white

### Community 142 - "Network.cpp"
Cohesion: 0.40
Nodes (4): dnsIP(), ipToStr(), localIP(), portal()

### Community 144 - "test_settings_template.cpp"
Cohesion: 0.40
Nodes (4): Result, changes, err, ok

### Community 147 - "Network.cpp"
Cohesion: 0.67
Nodes (3): initEthernet(), installRmii(), installSpiEth()

### Community 148 - "FUNDING.yml"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 149 - "CMakeLists.txt"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

### Community 151 - "test_settings_template.cpp"
Cohesion: 0.50
Nodes (4): esp32Pins(), test_check_pins_on_stored_values(), test_pins_checked_against_the_chip(), test_pins_in_lists_and_objects_checked()

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to
- `Suivi des plans de travail (index tasks/README.md)` → `Plan socle-depot : socle du fork ESPresense`  [AMBIGUOUS]
  tasks/README.md · relation: shares_data_with

## Knowledge Gaps
- **282 isolated node(s):** `count`, `estimate`, `head`, `lastRateCheck`, `MAX_READINGS` (+277 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1148 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Memory : idees deja essayees (heap)` connect `memory.md` to `BLE GAP et UUID`, `Découverte MQTT et horodatage`, `Serveur HTTP du module`, `Réglages SPIFFS et GPIO`, `Entrées GPIO et boutons`, `CMakeLists.txt`?**
  _High betweenness centrality (0.271) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `count`, `estimate`, `head` to the rest of the system?**
  _282 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Décodage capteurs BLE` be split into smaller, more focused modules?**
  _Cohesion score 0.05365686944634313 - nodes in this community are weakly interconnected._
- **Why does `Conception du squelette du fork ESPresense` connect `2026-12-13-squelette-depot-design.md` to `REPRISES_DEPOTS_VOISINS.md`, `README.md`, `2026-12-13-squelette-depot-design.md`, `memory.md`, `README.md`, `Communauté 119`, `outil-module.md`, `CMakeLists.txt`?**
  _High betweenness centrality (0.204) - this node is a cross-community bridge._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._
- **What is the exact relationship between `Suivi des plans de travail (index tasks/README.md)` and `Plan socle-depot : socle du fork ESPresense`?**
  _Edge tagged AMBIGUOUS (relation: shares_data_with) - confidence is low._