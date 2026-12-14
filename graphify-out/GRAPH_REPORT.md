# Graph Report - ESPresense  (2026-12-14)

## Corpus Check
- 322 files · ~158,490 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3388 nodes · 6544 edges · 177 communities (149 shown, 28 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 662 edges (avg confidence: 0.86)
- Token cost: 112,705 input · 0 output

## Community Hubs (Navigation)
- millis()
- Settings.cpp
- index_plans.mjs
- BleFingerprint
- Plan outil-module (sauvegarde, compilati
- Outil de module
- test_settings_template.cpp
- string()
- util.h
- HttpWebServer.cpp
- BleFingerprintCollection.cpp
- CommandPalette.svelte
- flash.py
- module.py
- Network.cpp
- with
- Conception du squelette du fork ESPresen
- with
- package.json
- Accès de l'annuaire (jeton, origine)
- I2C.cpp
- Ble.cpp
- masquer()
- steps
- module_http.py
- stores.ts
- test_serial_improv_packets.cpp
- SerialImprov.cpp
- idf.py
- GUI.cpp
- Cenv
- permissions
- devices/+page.svelte
- test_migration.cpp
- #lib
- Logger.cpp
- util.h
- test_ksensor.cpp
- Battery.cpp
- steps
- with
- Lanceur de commandes de l'annuaire
- module.py
- test_ahtx0.cpp
- BleFingerprint.cpp
- .github/release-drafter.yml
- with
- hardware/+page.svelte
- SettingsTemplate.h
- steps
- PowerMonitor.cpp
- test_migration.cpp
- regler()
- Advert
- flawfinder
- CommandPalette.svelte
- main/Settings.h
- steps
- Addressable
- LED.cpp
- Reprises des depots voisins (Tasmota, WL
- cpp.ts
- AdaptivePercentileRSSI
- ha-discovery.yml
- cstring
- LED
- Memory : idees deja essayees (heap)
- Bancs du serveur de l'annuaire
- TemplateImport.svelte
- benchmark_rssi.py
- check_stack_allocations.py
- OutputLogic.h
- mqtt.cpp
- steps
- env
- test_heap_watchdog.cpp
- @playwright/test
- mqtt.cpp
- .github/pr-labeler.yml
- workflows/pr-labeler.yml
- stack-usage.yml
- Registre de l'annuaire
- DataTable.svelte
- Command /commite (fork commit and push r
- SensirionSCD30.cpp
- TESTING.md (CI gates, host tests, HIL, c
- with
- cleanup
- SinglePWM.cpp
- parseBleSensorServiceData()
- Input
- Plan outil-module (sauvegarde, compilati
- BUILDING.md (ESP-IDF build, UI, releases
- AdaptivePercentileRSSI
- Client
- Etiquettes QR des modules
- AdaptivePercentileRSSI
- updates
- parseBleSensorManufacturerData()
- test_tele_json.cpp
- AGENTS.md (repo guidelines for agents)
- Output
- vite.config.ts
- network/+page.svelte
- unguarded-xsemaphoretake.yml
- Compiler et flasher ESPresense sous Wind
- AdaptivePercentileRSSI
- Outputs.cpp
- TestMain
- AdaptivePercentileRSSI
- test_cse7766.cpp
- TestScan
- scripts
- Regles de l'amont (AGENTS.md)
- rssi.h
- bug_report.yml
- Battery.cpp
- parseTeltonikaEye()
- Support tiers (Tier 1, Tier 2, help want
- PinSelect.svelte
- test_native_ble_axis_disabled/test_main.
- feature_request.yml
- ble_uuid_any_t
- Pending
- ControlType
- Tests Playwright de l'UI ESPresense (REA
- test_close.cpp
- string()
- SpiEthBoard
- SensirionSCD30.cpp
- stores.ts
- Format des plans suivis (tasks/plans)
- MockWebSocket
- Command /commite (fork commit and push r
- auto_assign.yml
- stale.yml
- espota.py
- BTHome.h
- util.h
- parseGoveeH5105()
- dependencies
- EthBoard
- tsconfig.json
- hardware.spec.ts
- BleFingerprint::report() adaptive interv
- PinMode
- .__init__()
- command-palette.spec.ts
- chr()
- build_timestamp.cpp
- Commits et push (francais sans accents, 
- FUNDING.yml
- inputs
- main/CMakeLists.txt (composant main)
- SensirionSCD30.cpp
- SHT.cpp
- espota.py
- agent.sh
- build.sh
- flash.sh
- +layout.ts
- index_plans_edition.sh
- rappel_apres_compactage.sh
- verifie_synchro_fork.sh
- Ble.cpp
- Ble.cpp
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
10. `Lanceur` - 29 edges

## Surprising Connections (you probably didn't know these)
- `Action flash --premier (effacement + flash par cable)` --references--> `flasher_cable()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Action sauvegarde (reglages + modele materiel, secrets en @secret)` --references--> `sauvegarder()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/sauvegarde.py
- `modules/rdc/cuisine/esp32s3-rdc-cuisine.cenv` --references--> `slugify()`  [INFERRED]
  tasks/plans/module-cuisine.md → components/utils/string_utils.cpp
- `Action regle (essai a blanc, diff, confirmation, ecriture)` --references--> `regler()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/module.py
- `Action flash par le reseau (binaire servi sur le port 8266)` --references--> `flasher_url()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Confirmation d'une commande par l'entrée standard** — tasks_plans_annuaire_confirmation_entree_standard, outils_espresense_annuaire_lanceur_lanceur, outils_espresense_module_demander, tasks_plans_annuaire_marqueur_egal_invite [EXTRACTED 1.00]
- **Noyau de l'annuaire (registre, lanceur, accès, serveur, page)** — outils_espresense_annuaire_registre_commande, outils_espresense_annuaire_lanceur_lanceur, outils_espresense_annuaire_acces_acces, outils_espresense_annuaire_serveur_cree, outils_espresense_annuaire_page [EXTRACTED 1.00]
- **Fork commit and push gate (commite, controleur-secrets, verificateur-plans, preparateur-push)** — _claude_commands_commite, _claude_agents_controleur_secrets, _claude_agents_verificateur_plans, _claude_agents_preparateur_push [EXTRACTED 1.00]
- **Cycle de deploiement d'un module depuis son .cenv** — docs_superpowers_specs_2026_12_13_squelette_depot_design_action_compile, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_flash, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_wifi, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_regle, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_sauvegarde [EXTRACTED 1.00]
- **Actions de module.py (compile, sauvegarde, flash, wifi, regle)** — tasks_plans_outil_module_module_py, tasks_plans_outil_module_a4_compilation_idf, tasks_plans_outil_module_a5_sauvegarde, tasks_plans_outil_module_a6_flash, tasks_plans_outil_module_a7_wifi_improv, tasks_plans_outil_module_a8_regle_journal [EXTRACTED 1.00]
- **Sequence du premier deploiement : flash --premier, wifi, regle --mdp, sauvegarde** — outils_docs_guides_outils_module_premier_déploiement_d_un_module, outils_docs_guides_outils_module_action_flash_premier, outils_docs_guides_outils_module_action_wifi, outils_docs_guides_outils_module_action_regle_mdp, outils_docs_guides_outils_module_action_sauvegarde [EXTRACTED 1.00]
- **Plans suivis selon le format de tasks/plans et son index** — tasks_plans__format, tasks_plans_annuaire, tasks_plans_berry_etude, tasks_plans_configurateur_env, tasks_plans_contributions_amont, tasks_plans_etiquettes_qr, tasks_plans_module_cuisine, tasks_plans_partitions, tasks_plans_syslog [EXTRACTED 1.00]
- **Contrôle des requêtes : Host, X-Annuaire, Origin et jeton** — tasks_plans_annuaire_acces_pc_jeton_reseau, outils_docs_guides_outils_annuaire_acces_local_et_reseau, outils_docs_guides_outils_annuaire_controle_des_post, outils_espresense_annuaire_acces_acces, outils_espresense_annuaire_page_appel [INFERRED 0.85]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]
- **Chaîne anti-fuite de secrets du dépôt public** — tasks_plans_socle_depot_a2_git_crypt, tasks_plans_socle_depot_a2_valeurs_ini, tasks_plans_socle_depot_a2_scan_py, tasks_plans_socle_depot_a2_hook_pre_commit, tasks_plans_socle_depot_agent_controleur_secrets, tasks_plans_socle_depot_agent_preparateur_push [INFERRED 0.85]

## Communities (177 total, 28 thin omitted)

### Community 0 - "millis()"
Cohesion: 0.03
Nodes (95): Loop(), readSensor(), SendDiscovery(), SerialReport(), Setup(), status(), waitIdle(), cmd() (+87 more)

### Community 1 - "Settings.cpp"
Cohesion: 0.04
Nodes (67): Command(), onMqttMessage(), setMqttUrl(), setup(), ConnectToWifi(), clampRssi(), add(), apply() (+59 more)

### Community 2 - "index_plans.mjs"
Cohesion: 0.05
Nodes (46): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+38 more)

### Community 3 - "BleFingerprint"
Cohesion: 0.03
Nodes (40): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+32 more)

### Community 4 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.09
Nodes (58): Journal du module cuisine, Entrée journal : écoute MQTT (2026-12-14 20:27), Entrée journal : flash par câble (2026-12-14 20:22), Entrée journal : flash par URL (2026-12-14 20:52), Entrées journal : réglages (annulé, 2 changés, rien à changer), Entrée journal : sauvegarde manuelle (2026-12-14 20:24), Entrée journal : Wi-Fi donné (2026-12-14 20:23), Plan module-cuisine (module ESPresense de la cuisine, rdc) (+50 more)

### Community 5 - "Outil de module"
Cohesion: 0.06
Nodes (35): Action compile (build/<env>/, defines de [compilation]), Action flash --premier (effacement + flash par cable), Action flash par le reseau (binaire servi sur le port 8266), Action regle --mdp (mqtt_user/mqtt_pass par /wifi/main), Action sauvegarde (reglages + modele materiel, secrets en @secret), Action wifi (Improv sur port serie), Adresse du module rangee en secret (adresse_<env>), Carte en USB natif (-cdc) : port qui redemarre et change (+27 more)

### Community 6 - "test_settings_template.cpp"
Cohesion: 0.06
Nodes (48): pinFieldsOf(), PinFields, SettingSpec, max, min, options, pin, pinFields (+40 more)

### Community 7 - "string()"
Cohesion: 0.08
Nodes (36): hexStrRev(), hextob(), hextostr(), kebabify(), lower(), ltrim(), normalizeWordSeparators(), prefixExists() (+28 more)

### Community 8 - "util.h"
Cohesion: 0.06
Nodes (10): uuidEq(), TCallbackBool, TCallbackFingerprint, Command(), onConnect(), BleFingerprint, ConnectToWifi(), indexOf() (+2 more)

### Community 9 - "HttpWebServer.cpp"
Cohesion: 0.10
Nodes (36): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+28 more)

### Community 10 - "BleFingerprintCollection.cpp"
Cohesion: 0.07
Nodes (40): AcquireNext(), acquireSlot(), addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, CleanupOldFingerprints() (+32 more)

### Community 11 - "CommandPalette.svelte"
Cohesion: 0.06
Nodes (41): active, activeKey, back(), close(), configList, configsReady, current, deviceList (+33 more)

### Community 12 - "flash.py"
Cohesion: 0.09
Nodes (10): main(), annoncer_url(), ecrire_adresse(), flasher_cable(), flasher_url(), ip_dans_journal(), ip_du_pc(), redemarrer() (+2 more)

### Community 13 - "module.py"
Cohesion: 0.11
Nodes (10): Guide de l'annuaire des outils, Lancement par python -m outils_espresense.annuaire, Onglet Outils, tuile Module, Second lancement et port occupé (codes 0 et 1), Aiguillage de la documentation (INDEX.md), Occupe, dossier_donnees(), est_annuaire() (+2 more)

### Community 14 - "Network.cpp"
Cohesion: 0.06
Nodes (16): bssid(), connect(), dnsIP(), ethHasIp(), hostname(), initEthernet(), installRmii(), installSpiEth() (+8 more)

### Community 15 - "with"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 16 - "Conception du squelette du fork ESPresen"
Cohesion: 0.08
Nodes (27): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Agent diagnostic-synchro-fork, Hook pre-commit scripts/git-hooks/pre-commit, Secrets (depot PUBLIC, git-crypt), Synchro du fork (hook verifie_synchro_fork.sh), Conception du squelette du fork ESPresense, Action compile (rejoue build.sh avec FORK_DEFS) (+19 more)

### Community 17 - "with"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 18 - "package.json"
Cohesion: 0.07
Nodes (37): chalk, change-case, @gfx/zopfli, jsdom, mime, nodemon, postcss, @skeletonlabs/skeleton (+29 more)

### Community 19 - "Accès de l'annuaire (jeton, origine)"
Cohesion: 0.09
Nodes (11): Acces, est_local(), ips_reseau(), _port(), cree(), do_GET(), do_POST(), repondre() (+3 more)

### Community 20 - "I2C.cpp"
Cohesion: 0.12
Nodes (30): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+22 more)

### Community 21 - "Ble.cpp"
Cohesion: 0.06
Nodes (8): AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, ReadPeerIrk(), SetModelNumber(), StopAdvertising()

### Community 22 - "masquer()"
Cohesion: 0.12
Nodes (9): charger_valeurs(), ecrire_valeur(), masquer(), resoudre(), executer(), journaliser(), main(), _sauvegarde_auto() (+1 more)

### Community 23 - "steps"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 24 - "module_http.py"
Cohesion: 0.13
Nodes (14): Action regle (essai a blanc, diff, confirmation, ecriture), appliquer_modele(), ecrire(), essayer_modele(), lire_modele(), lire_reglages(), lire_types(), ModuleCoupe (+6 more)

### Community 25 - "stores.ts"
Cohesion: 0.10
Nodes (24): options, Column, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, mobileMenuOpen (+16 more)

### Community 26 - "test_serial_improv_packets.cpp"
Cohesion: 0.14
Nodes (25): AppendChecksum(), BuildInfoResponse(), BuildRPCResponse(), BuildStateResponse(), DecodeWifiCredentials(), PacketBuffer, data, size (+17 more)

### Community 27 - "SerialImprov.cpp"
Cohesion: 0.09
Nodes (24): handleImprovPacket(), ImprovPacketByte, Length, PacketType, RPC_CommandType, Version, ImprovPacketType, Current_State (+16 more)

### Community 28 - "idf.py"
Cohesion: 0.12
Nodes (12): commande_build(), compiler(), environnement_idf(), fork_defs(), garder_variable(), idf_py(), python_idf(), sans_msys() (+4 more)

### Community 29 - "GUI.cpp"
Cohesion: 0.11
Nodes (13): Display, Added(), Close(), Command(), Connected(), Counting(), Input(), Left() (+5 more)

### Community 30 - "Cenv"
Cohesion: 0.14
Nodes (7): Cenv, nom_sauvegarde(), purger(), sauvegarder(), FauxModule, creer(), TestSauvegarde

### Community 31 - "permissions"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 32 - "devices/+page.svelte"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 33 - "test_migration.cpp"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 34 - "#lib"
Cohesion: 0.10
Nodes (18): svelte, svelte@^5.60.2, displayIcon, IconDef, icons, name, props, Item (+10 more)

### Community 35 - "Logger.cpp"
Cohesion: 0.10
Nodes (7): close, runUpdate(), task(), Logger, loggerVprintf(), tcpTask(), tcpWrite()

### Community 37 - "test_ksensor.cpp"
Cohesion: 0.18
Nodes (23): acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16(), assertAcceleration(), assertEmpty() (+15 more)

### Community 38 - "Battery.cpp"
Cohesion: 0.12
Nodes (16): adcMilliVolts(), enabled(), Gauge, AXP192, BQ27220, leadAcidPercent(), liIonPercent(), refresh() (+8 more)

### Community 39 - "steps"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 40 - "with"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 41 - "Lanceur de commandes de l'annuaire"
Cohesion: 0.17
Nodes (6): Données sous LOCALAPPDATA outils_espresense, Lanceur, attendre(), py(), TestLanceur, Base

### Community 42 - "module.py"
Cohesion: 0.13
Nodes (22): page.html (page de l'annuaire), ACTIONS (les cinq actions de module), appel (fetch JSON, POST avec X-Annuaire), boutons, chargeModules, el (création d'élément par textContent), lance, montreEtat (+14 more)

### Community 43 - "test_ahtx0.cpp"
Cohesion: 0.10
Nodes (17): busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration(), sendSensorDiscovery() (+9 more)

### Community 44 - "BleFingerprint.cpp"
Cohesion: 0.17
Nodes (7): hexStr(), beaconUuid(), ble_ll_resolv_rpa(), BleFingerprint::BleFingerprint(), bt_encrypt_be(), queryBackoffMs(), getNowMs()

### Community 45 - ".github/release-drafter.yml"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 46 - "with"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 47 - "hardware/+page.svelte"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 48 - "SettingsTemplate.h"
Cohesion: 0.11
Nodes (17): checkPins(), parseTemplate(), pinProblem(), PinRules, adc1, exists, output, reserved (+9 more)

### Community 49 - "steps"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 50 - "PowerMonitor.cpp"
Cohesion: 0.12
Nodes (10): Setup(), applySel(), attach(), Loop(), pubValue(), readCse(), Setup(), setupCse() (+2 more)

### Community 51 - "test_migration.cpp"
Cohesion: 0.13
Nodes (14): inputs, app0Partition(), connectToMqtt(), loop(), loopTask(), onAdvert(), reconnect(), reportBuffer() (+6 more)

### Community 52 - "regler()"
Cohesion: 0.18
Nodes (6): lire_cenv(), trouver_cenv(), regler(), ecrit(), TestCenv, TestRegle

### Community 53 - "Advert"
Cohesion: 0.10
Nodes (8): addrEq(), Advert, addr, data, eventType, len, rssi, svcDataWidth()

### Community 54 - "flawfinder"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 55 - "CommandPalette.svelte"
Cohesion: 0.17
Nodes (20): advance(), onFindKey(), startFind(), tagFingerprint(), Device, unstableId(), Candidate, FOLLOW (+12 more)

### Community 56 - "main/Settings.h"
Cohesion: 0.15
Nodes (12): checkForUpdates(), Command(), firmwareUpdate(), getFirmwareUrl(), getVersionMarker(), giveUp(), headEvent(), Loop() (+4 more)

### Community 57 - "steps"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 58 - "Addressable"
Cohesion: 0.12
Nodes (12): Addressable, cnt, pin, strip, type, getStripConfig(), scale(), Color (+4 more)

### Community 59 - "LED.cpp"
Cohesion: 0.14
Nodes (9): Connected(), Count(), Counting(), Loop(), Motion(), Portal(), Setup(), Update() (+1 more)

### Community 60 - "Reprises des depots voisins (Tasmota, WL"
Cohesion: 0.12
Nodes (20): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), ACL du broker : espresense/# absent des droits des cartes, Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils (+12 more)

### Community 61 - "cpp.ts"
Cohesion: 0.15
Nodes (18): Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats, contentTypeFor(), collectFinalAssets() (+10 more)

### Community 62 - "AdaptivePercentileRSSI"
Cohesion: 0.11
Nodes (19): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+11 more)

### Community 63 - "ha-discovery.yml"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 64 - "cstring"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 65 - "LED"
Cohesion: 0.14
Nodes (11): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+3 more)

### Community 66 - "Memory : idees deja essayees (heap)"
Cohesion: 0.13
Nodes (18): Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN (+10 more)

### Community 68 - "TemplateImport.svelte"
Cohesion: 0.15
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 69 - "benchmark_rssi.py"
Cohesion: 0.18
Nodes (9): pid_vivant(), git(), main(), proteges(), valeurs_connues(), build_filters(), calibration(), evaluate() (+1 more)

### Community 70 - "check_stack_allocations.py"
Cohesion: 0.16
Nodes (8): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size()

### Community 71 - "OutputLogic.h"
Cohesion: 0.16
Nodes (13): outputLevel(), outputParsePayload(), OutputPowerOn, Off, On, Restore, outputPowerOnState(), test_bad_payload_leaves_output_alone() (+5 more)

### Community 72 - "mqtt.cpp"
Cohesion: 0.12
Nodes (5): isOwnDiscovery(), onEvent(), pruneIfStale(), Setup(), stackLeft()

### Community 73 - "steps"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 74 - "env"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 75 - "test_heap_watchdog.cpp"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 76 - "@playwright/test"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 77 - "mqtt.cpp"
Cohesion: 0.26
Nodes (17): slugify(), SendDiscovery(), SendDiscovery(), sendTelemetry(), announce(), chipModel(), commonDiscovery(), sendBinarySensorDiscovery() (+9 more)

### Community 78 - ".github/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 79 - "workflows/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 80 - "stack-usage.yml"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 81 - "Registre de l'annuaire"
Cohesion: 0.19
Nodes (3): commande(), modules(), TestRegistre

### Community 82 - "DataTable.svelte"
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

### Community 83 - "Command /commite (fork commit and push r"
Cohesion: 0.18
Nodes (15): Agent analyste-journaux-build (read-only build log analyst), Agent local memory (memory: local, facts with proof, no secrets), Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master (+7 more)

### Community 84 - "SensirionSCD30.cpp"
Cohesion: 0.19
Nodes (8): command(), crc(), decode(), Loop(), readWords(), requestReply(), runSensor(), submit()

### Community 85 - "TESTING.md (CI gates, host tests, HIL, c"
Cohesion: 0.18
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), README.md (ESPresense project overview), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker) (+7 more)

### Community 86 - "with"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 87 - "cleanup"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 88 - "SinglePWM.cpp"
Cohesion: 0.17
Nodes (5): SinglePWM, inited, inverted, pin, SinglePWM::SinglePWM()

### Community 89 - "parseBleSensorServiceData()"
Cohesion: 0.23
Nodes (12): parseBleSensorServiceData(), assertEmpty(), test_alternate_encodings_and_first_channel(), test_documented_v1_example(), test_documented_v2_example(), test_mixed_v2_objects(), test_rejects_bad_v1_and_encrypted_service(), test_rejects_bad_v2_without_partial_readings() (+4 more)

### Community 90 - "Input"
Cohesion: 0.12
Nodes (15): GetRole(), Input, index, inverted, last, lastMillis, name, pin (+7 more)

### Community 91 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.15
Nodes (16): Leçons du dépôt ESPresense, MAC, IP et noms d'hôte seulement dans secrets/, Copie entre dépôts qui écrase un fichier, En-têtes UI régénérés : version de l'amont, Exclusion de secrets/ propre à chaque clone, Fichiers temporaires graphify : suppression après vérification, core.hooksPath toujours relatif, Identité noreply avant le premier push public (+8 more)

### Community 92 - "BUILDING.md (ESP-IDF build, UI, releases"
Cohesion: 0.19
Nodes (14): Frequent ESP-IDF build/flash failure causes catalogue, BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Web UI build (npm run build, Node 22+, committed ui_*.h headers), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector) (+6 more)

### Community 93 - "AdaptivePercentileRSSI"
Cohesion: 0.29
Nodes (10): central90Width(), follows_a_gradual_change(), gap_discards_old_estimate_across_millis_rollover(), noisy_links_follow_a_persistent_step(), observe(), promoted_fingerprint_keeps_estimate_and_continues_independently(), repeated_stationary_observations_reduce_distance_jitter(), short_burst_cannot_shrink_a_full_ring_below_its_live_count() (+2 more)

### Community 94 - "Client"
Cohesion: 0.23
Nodes (6): addrStr(), Client, conn, StopScan(), waitPending(), requestData()

### Community 95 - "Etiquettes QR des modules"
Cohesion: 0.16
Nodes (14): Etiquettes QR de Tasmota (seuils de lisibilite), Onglet Plans, Configurateur d'environnement, A1 Formulaire a volets pour le .cenv, A2 Ecriture du .cenv avec differentiel, Etiquettes QR des modules, A1 Firmware : define QR_TEXTE et page UI, A2 Outil d'impression des etiquettes (+6 more)

### Community 96 - "AdaptivePercentileRSSI"
Cohesion: 0.30
Nodes (4): constrain(), millis(), average_interval_over_window(), two_sample_example()

### Community 97 - "updates"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 98 - "parseBleSensorManufacturerData()"
Cohesion: 0.29
Nodes (10): parseBleSensorManufacturerData(), assertEmpty(), test_dispatch_and_missing_fields(), test_invalid_fields_reject_entire_frame(), test_ksensor_axes_and_system_percentage_dispatch(), test_ksensor_dispatch_preserves_eddystone_frames(), test_new_advertisements_do_not_reuse_previous_readings(), test_truncated_frames_never_return_partial_readings() (+2 more)

### Community 99 - "test_tele_json.cpp"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 100 - "AGENTS.md (repo guidelines for agents)"
Cohesion: 0.21
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), BLE_AXIS compile flag (acceleration off by default, 8 bytes per fingerprint) (+2 more)

### Community 101 - "Output"
Cohesion: 0.15
Nodes (12): Output, fixed, index, input, inverted, lastInput, name, pin (+4 more)

### Community 102 - "vite.config.ts"
Cohesion: 0.15
Nodes (11): @rollup/plugin-strip, @sveltejs/adapter-static, @sveltejs/vite-plugin-svelte, @tailwindcss/vite, vite, @rollup/plugin-strip@^3.0.4, @sveltejs/adapter-static@^4.0.1, @sveltejs/vite-plugin-svelte@^7.3.3 (+3 more)

### Community 103 - "network/+page.svelte"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 104 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 105 - "Compiler et flasher ESPresense sous Wind"
Cohesion: 0.18
Nodes (12): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Flasher par cable (idf.py flash, esptool erase-flash), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine (+4 more)

### Community 106 - "AdaptivePercentileRSSI"
Cohesion: 0.23
Nodes (3): rssiToDistance(), known_points(), matches_pow10()

### Community 107 - "Outputs.cpp"
Cohesion: 0.27
Nodes (7): Command(), ConnectToWifi(), live(), Loop(), publish(), SendDiscovery(), SendOnline()

### Community 109 - "AdaptivePercentileRSSI"
Cohesion: 0.33
Nodes (6): full_buffer_fits_scratch(), instances_do_not_share_state(), matches_reference_and_rejects_outliers(), reference(), set_window_on_empty_buffer_is_safe(), shrinking_window_drops_old_readings()

### Community 110 - "test_cse7766.cpp"
Cohesion: 0.33
Nodes (7): cse24(), cseDecode(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 112 - "scripts"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 113 - "Regles de l'amont (AGENTS.md)"
Cohesion: 0.20
Nodes (7): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Binaire sous 1920 Ko (app0/app1 0x1E0000), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), FORK_DEFS et cache CMake (-DFORK_DEFS= pour les retirer)

### Community 114 - "rssi.h"
Cohesion: 0.22
Nodes (4): eddystone1mRssi(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference(), rssi_settings_clamp_instead_of_wrapping()

### Community 115 - "bug_report.yml"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 116 - "Battery.cpp"
Cohesion: 0.36
Nodes (7): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte()

### Community 117 - "parseTeltonikaEye()"
Cohesion: 0.31
Nodes (7): parseTeltonikaEye(), test_battery_only(), test_low_battery_without_voltage(), test_negative_temperature(), test_rejects_other_frames(), test_truncated_field_is_not_read(), test_wiki_example_all_sensors()

### Community 118 - "Support tiers (Tier 1, Tier 2, help want"
Cohesion: 0.22
Nodes (10): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S31 preview target draft PR (#2571), ESP32-S3 Tier 1 (+2 more)

### Community 119 - "PinSelect.svelte"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 120 - "test_native_ble_axis_disabled/test_main."
Cohesion: 0.22
Nodes (4): HasAxes, HasAxes<T, std::void_t<decltype(T::accelX)>>, test_legacy_axes_do_not_prevent_voltage_temperature(), test_v2_axes_and_battery_metadata()

### Community 121 - "feature_request.yml"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 122 - "ble_uuid_any_t"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 123 - "Pending"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 124 - "ControlType"
Cohesion: 0.22
Nodes (8): Addressable::Addressable(), ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status

### Community 125 - "Tests Playwright de l'UI ESPresense (REA"
Cohesion: 0.31
Nodes (8): Cles localStorage theme et darkMode, Script inline d'initialisation du theme clair/sombre, Tests Playwright de l'UI ESPresense (README), Couverture actuelle et TODO (Settings, navigation, mode sombre, WebSocket), data-table.spec.ts : composant DataTable (tri, filtre, lignes, etats vides), hardware.spec.ts : page Hardware (formulaire, sauvegarde, redemarrage, erreurs), Endpoints API mockes : /wifi/hardware, /wifi/extras, /json, /json/devices, /json/configs, /restart, /ws, Playwright (outil de tests de bout en bout)

### Community 126 - "test_close.cpp"
Cohesion: 0.32
Nodes (4): nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once()

### Community 127 - "string()"
Cohesion: 0.25
Nodes (3): QueryReport, id, payload

### Community 128 - "SpiEthBoard"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 129 - "SensirionSCD30.cpp"
Cohesion: 0.25
Nodes (8): Phase, Busy, Disabled, Idle, MeasurementReply, ReadyReply, Sample, Starting

### Community 130 - "stores.ts"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 131 - "Format des plans suivis (tasks/plans)"
Cohesion: 0.36
Nodes (8): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan

### Community 132 - "MockWebSocket"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 133 - "Command /commite (fork commit and push r"
Cohesion: 0.33
Nodes (6): Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /fin-de-session (session handover), Mini-export de passation (tasks/export-session-*.md, local only), Command /reprise-session (resumes from the mini-export), Bilan : ce qui a raté (nom d'usine, carte graphify, deux preuves d'A3)

### Community 134 - "auto_assign.yml"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 135 - "stale.yml"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 136 - "espota.py"
Cohesion: 0.43
Nodes (4): main(), parse_args(), serve(), update_progress()

### Community 137 - "BTHome.h"
Cohesion: 0.67
Nodes (5): integer(), measurement(), objectSize(), parseV1(), parseV2()

### Community 138 - "util.h"
Cohesion: 0.33
Nodes (7): beaconMajor(), beaconMinor(), Loop(), SendDiscovery(), Setup(), sendConfig(), micros()

### Community 139 - "parseGoveeH5105()"
Cohesion: 0.38
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 140 - "dependencies"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 141 - "EthBoard"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 142 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 143 - "hardware.spec.ts"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 144 - "BleFingerprint::report() adaptive interv"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 145 - "PinMode"
Cohesion: 0.40
Nodes (5): PinMode, INPUT, INPUT_PULLDOWN, INPUT_PULLUP, OUTPUT

### Community 146 - ".__init__()"
Cohesion: 0.60
Nodes (3): do_GET(), do_POST(), repondre()

### Community 150 - "Commits et push (francais sans accents, "
Cohesion: 0.50
Nodes (3): Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent preparateur-push

### Community 151 - "FUNDING.yml"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 152 - "inputs"
Cohesion: 0.50
Nodes (4): default, description, required, docs_ref

### Community 153 - "main/CMakeLists.txt (composant main)"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

### Community 154 - "SensirionSCD30.cpp"
Cohesion: 0.50
Nodes (4): Request, Poll, ReadMeasurement, ReadReady

### Community 155 - "SHT.cpp"
Cohesion: 0.50
Nodes (4): Kind, NONE, SHT3X, SHT4X

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to

## Knowledge Gaps
- **303 isolated node(s):** `count`, `estimate`, `head`, `lastRateCheck`, `MAX_READINGS` (+298 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1242 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **28 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ui/src/app.html (gabarit SvelteKit)` connect `Etiquettes QR des modules` to `#lib`, `Tests Playwright de l'UI ESPresense (REA`?**
  _High betweenness centrality (0.191) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `count`, `estimate`, `head` to the rest of the system?**
  _303 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `millis()` be split into smaller, more focused modules?**
  _Cohesion score 0.030524071372461003 - nodes in this community are weakly interconnected._
- **Why does `A1 Firmware : define QR_TEXTE et page UI` connect `Etiquettes QR des modules` to `Conception du squelette du fork ESPresen`?**
  _High betweenness centrality (0.190) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Param` (e.g. with `getHandler()` and `postHandler()`) actually correct?**
  _`Param` has 2 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._