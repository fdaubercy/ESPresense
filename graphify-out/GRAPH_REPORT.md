# Graph Report - ESPresense  (2026-12-14)

## Corpus Check
- 326 files · ~159,704 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3428 nodes · 6623 edges · 193 communities (169 shown, 24 thin omitted)
- Extraction: 90% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 668 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- index_plans.mjs
- BleFingerprint
- Outil de module
- Plan outil-module (sauvegarde, compilati
- HttpWebServer.cpp
- Bancs du serveur de l'annuaire
- package.json
- Logger.cpp
- BleFingerprintCollection.cpp
- flash.py
- CommandPalette.svelte
- SettingsTemplate.h
- with
- with
- Ble.cpp
- Settings.cpp
- I2C.cpp
- test_settings_template.cpp
- util.h
- millis()
- #lib
- module.py
- steps
- module_http.py
- test_serial_improv_packets.cpp
- GUI.cpp
- idf.py
- OutputLogic.h
- SerialImprov.cpp
- Lanceur de commandes de l'annuaire
- util.h
- permissions
- string()
- devices/+page.svelte
- test_migration.cpp
- PowerMonitor.cpp
- check_stack_allocations.py
- test_ksensor.cpp
- test_ahtx0.cpp
- Battery.cpp
- mqtt.cpp
- steps
- with
- LED
- .github/release-drafter.yml
- with
- flash.py
- cpp.ts
- hardware/+page.svelte
- steps
- Accès de l'annuaire (jeton, origine)
- Etiquettes QR des modules
- CommandPalette.svelte
- DataTable.svelte
- BleFingerprint.cpp
- Advert
- Network.cpp
- flawfinder
- module.py
- main/Settings.h
- steps
- Reprises des depots voisins (Tasmota, WL
- masquer()
- stores.ts
- benchmark_rssi.py
- AdaptivePercentileRSSI
- ha-discovery.yml
- cstring
- LED.cpp
- Settings.cpp
- Memory : idees deja essayees (heap)
- SensirionSCD30.cpp
- Cenv
- TemplateImport.svelte
- test_migration.cpp
- steps
- env
- Addressable
- test_heap_watchdog.cpp
- @playwright/test
- .github/pr-labeler.yml
- workflows/pr-labeler.yml
- stack-usage.yml
- SinglePWM.cpp
- Registre de l'annuaire
- Command /commite (fork commit and push r
- TESTING.md (CI gates, host tests, HIL, c
- BleFingerprint.cpp
- with
- cleanup
- parseBleSensorServiceData()
- BUILDING.md (ESP-IDF build, UI, releases
- flash.py
- Client
- Settings.cpp
- millis()
- Outputs.cpp
- build_timestamp.cpp
- AdaptivePercentileRSSI
- AdaptivePercentileRSSI
- updates
- parseBleSensorManufacturerData()
- util.h
- ControlType
- test_tele_json.cpp
- Plan outil-module (sauvegarde, compilati
- AGENTS.md (repo guidelines for agents)
- Conception du squelette du fork ESPresen
- util.h
- Plan outil-module (sauvegarde, compilati
- network/+page.svelte
- unguarded-xsemaphoretake.yml
- AdaptivePercentileRSSI
- regler()
- Tests Playwright de l'UI ESPresense (REA
- Conception du squelette du fork ESPresen
- AdaptivePercentileRSSI
- test_cse7766.cpp
- millis()
- Input
- millis()
- module.py
- TestMain
- scripts
- Regles de l'amont (AGENTS.md)
- bug_report.yml
- Settings.cpp
- Battery.cpp
- millis()
- Settings.cpp
- parseTeltonikaEye()
- Support tiers (Tier 1, Tier 2, help want
- PinSelect.svelte
- string()
- Compiler et flasher ESPresense sous Wind
- Conception du squelette du fork ESPresen
- rssi.h
- test_native_ble_axis_disabled/test_main.
- feature_request.yml
- millis()
- ble_uuid_any_t
- Pending
- BleFingerprintCollection.cpp
- millis()
- millis()
- regler()
- stores.ts
- Conception du squelette du fork ESPresen
- SpiEthBoard
- SensirionSCD30.cpp
- millis()
- Format des plans suivis (tasks/plans)
- MockWebSocket
- Command /commite (fork commit and push r
- Network.cpp
- auto_assign.yml
- stale.yml
- BTHome.h
- parseGoveeH5105()
- dependencies
- EthBoard
- tsconfig.json
- hardware.spec.ts
- BleFingerprint::report() adaptive interv
- Addressable
- Settings.cpp
- test_close.cpp
- Conception du squelette du fork ESPresen
- Network.cpp
- mqtt.cpp
- Bancs de la page Plans
- command-palette.spec.ts
- chr()
- Network.cpp
- FUNDING.yml
- main/CMakeLists.txt (composant main)
- agent.sh
- build.sh
- flash.sh
- Network.cpp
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
8. `Lanceur` - 30 edges
9. `AdaptivePercentileRSSI` - 30 edges
10. `pub()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `POST : en-tête X-Annuaire et origine locale` --references--> `Acces`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/acces.py
- `Action flash --premier (effacement + flash par cable)` --references--> `flasher_cable()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Lancement par python -m outils_espresense.annuaire` --references--> `main()`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/serveur.py
- `Second lancement et port occupé (codes 0 et 1)` --references--> `main()`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/serveur.py
- `Données sous LOCALAPPDATA outils_espresense` --references--> `Lanceur`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/lanceur.py

## Import Cycles
- None detected.

## Hyperedges (group relationships)
- **Confirmation d'une commande par l'entrée standard** — tasks_plans_annuaire_confirmation_entree_standard, outils_espresense_annuaire_lanceur_lanceur, outils_espresense_module_demander, tasks_plans_annuaire_marqueur_egal_invite, outils_espresense_annuaire_page_appliquer, outils_espresense_annuaire_page_annuler [EXTRACTED 1.00]
- **Noyau de l'annuaire (registre, lanceur, accès, serveur, page)** — outils_espresense_annuaire_registre_commande, outils_espresense_annuaire_lanceur_lanceur, outils_espresense_annuaire_acces_acces, outils_espresense_annuaire_serveur_cree, outils_espresense_annuaire_page [EXTRACTED 1.00]
- **Fork commit and push gate (commite, controleur-secrets, verificateur-plans, preparateur-push)** — _claude_commands_commite, _claude_agents_controleur_secrets, _claude_agents_verificateur_plans, _claude_agents_preparateur_push [EXTRACTED 1.00]
- **Cycle de deploiement d'un module depuis son .cenv** — docs_superpowers_specs_2026_12_13_squelette_depot_design_action_compile, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_flash, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_wifi, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_regle, docs_superpowers_specs_2026_12_13_squelette_depot_design_action_sauvegarde [EXTRACTED 1.00]
- **Actions de module.py (compile, sauvegarde, flash, wifi, regle)** — tasks_plans_outil_module_module_py, tasks_plans_outil_module_a4_compilation_idf, tasks_plans_outil_module_a5_sauvegarde, tasks_plans_outil_module_a6_flash, tasks_plans_outil_module_a7_wifi_improv, tasks_plans_outil_module_a8_regle_journal [EXTRACTED 1.00]
- **Sequence du premier deploiement : flash --premier, wifi, regle --mdp, sauvegarde** — outils_docs_guides_outils_module_premier_déploiement_d_un_module, outils_docs_guides_outils_module_action_flash_premier, outils_docs_guides_outils_module_action_wifi, outils_docs_guides_outils_module_action_regle_mdp, outils_docs_guides_outils_module_action_sauvegarde [EXTRACTED 1.00]
- **Plans suivis selon le format de tasks/plans et son index** — tasks_plans__format, tasks_plans_annuaire, tasks_plans_berry_etude, tasks_plans_configurateur_env, tasks_plans_contributions_amont, tasks_plans_etiquettes_qr, tasks_plans_module_cuisine, tasks_plans_partitions, tasks_plans_syslog [EXTRACTED 1.00]
- **Progression des plans : plans.mjs, plans.py, page et README** — tasks_plans_annuaire_plans_mjs, outils_espresense_annuaire_plans_plans, outils_espresense_annuaire_page_chargeplans, tasks_readme_index_plans_bloc [INFERRED 0.85]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]
- **Chaîne anti-fuite de secrets du dépôt public** — tasks_plans_socle_depot_a2_git_crypt, tasks_plans_socle_depot_a2_valeurs_ini, tasks_plans_socle_depot_a2_scan_py, tasks_plans_socle_depot_a2_hook_pre_commit, tasks_plans_socle_depot_agent_controleur_secrets, tasks_plans_socle_depot_agent_preparateur_push [INFERRED 0.85]

## Communities (193 total, 24 thin omitted)

### Community 0 - "index_plans.mjs"
Cohesion: 0.05
Nodes (46): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+38 more)

### Community 1 - "BleFingerprint"
Cohesion: 0.03
Nodes (40): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+32 more)

### Community 2 - "Outil de module"
Cohesion: 0.06
Nodes (35): Action compile (build/<env>/, defines de [compilation]), Action flash --premier (effacement + flash par cable), Action flash par le reseau (binaire servi sur le port 8266), Action regle --mdp (mqtt_user/mqtt_pass par /wifi/main), Action sauvegarde (reglages + modele materiel, secrets en @secret), Action wifi (Improv sur port serie), Adresse du module rangee en secret (adresse_<env>), Carte en USB natif (-cdc) : port qui redemarre et change (+27 more)

### Community 3 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.10
Nodes (51): Plan module-cuisine (module ESPresense de la cuisine, rdc), Droit topic readwrite espresense/# ajouté à l'ACL du broker, A1 : Compte MQTT du broker, A2 : Fichier du module, A3 : Premier déploiement (flash, wifi, regle, sauvegarde), Journaux flash_outil.log et serie_outil.log (preuves du flash --premier), Réglages regle --mdp (room Cuisine, mqtt_host, compte MQTT) puis relance à blanc, Sauvegarde manuelle 20261214-202401_manuelle.json (0 IP, 0 MAC en clair) (+43 more)

### Community 4 - "HttpWebServer.cpp"
Cohesion: 0.11
Nodes (34): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+26 more)

### Community 5 - "Bancs du serveur de l'annuaire"
Cohesion: 0.07
Nodes (11): cree(), do_GET(), do_POST(), repondre(), _Serveur, Base, port_libre(), TestDistant (+3 more)

### Community 6 - "package.json"
Cohesion: 0.06
Nodes (45): chalk, change-case, @gfx/zopfli, jsdom, mime, nodemon, postcss, @rollup/plugin-strip (+37 more)

### Community 7 - "Logger.cpp"
Cohesion: 0.06
Nodes (15): close, runUpdate(), task(), Logger, loggerVprintf(), tcpTask(), tcpWrite(), FreeDeleter (+7 more)

### Community 8 - "BleFingerprintCollection.cpp"
Cohesion: 0.07
Nodes (36): AcquireNext(), acquireSlot(), addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, CleanupOldFingerprints() (+28 more)

### Community 9 - "flash.py"
Cohesion: 0.10
Nodes (14): Cenv, lire_cenv(), trouver_cenv(), annoncer_url(), ecrire_adresse(), flasher_cable(), flasher_url(), ip_dans_journal() (+6 more)

### Community 10 - "CommandPalette.svelte"
Cohesion: 0.06
Nodes (40): active, activeKey, back(), close(), configList, configsReady, current, deviceList (+32 more)

### Community 11 - "SettingsTemplate.h"
Cohesion: 0.07
Nodes (34): pinFieldsOf(), checkPins(), parseTemplate(), PinFields, pinProblem(), PinRules, adc1, exists (+26 more)

### Community 12 - "with"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 13 - "with"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 14 - "Ble.cpp"
Cohesion: 0.06
Nodes (12): AdvertCallback, AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, Callbacks, Init() (+4 more)

### Community 15 - "Settings.cpp"
Cohesion: 0.10
Nodes (27): Command(), add(), checkbox(), dropdown(), Endpoint, name, params, file() (+19 more)

### Community 16 - "I2C.cpp"
Cohesion: 0.12
Nodes (30): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+22 more)

### Community 17 - "test_settings_template.cpp"
Cohesion: 0.11
Nodes (31): upgradeTemplateKeys(), esp32Pins(), parse(), registry(), Result, changes, err, ok (+23 more)

### Community 18 - "util.h"
Cohesion: 0.09
Nodes (4): uuidEq(), BleFingerprint, clampRssi(), rssi_settings_clamp_instead_of_wrapping()

### Community 19 - "millis()"
Cohesion: 0.07
Nodes (21): SendDiscovery(), SendDiscovery(), SendDiscovery(), Command(), Loop(), readFrame(), SendDiscovery(), SerialReport() (+13 more)

### Community 20 - "#lib"
Cohesion: 0.09
Nodes (19): svelte, svelte@^5.60.2, displayIcon, IconDef, icons, name, props, Item (+11 more)

### Community 21 - "module.py"
Cohesion: 0.14
Nodes (4): dossier_donnees(), est_annuaire(), main(), TestTuileModule

### Community 22 - "steps"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 23 - "module_http.py"
Cohesion: 0.13
Nodes (14): Action regle (essai a blanc, diff, confirmation, ecriture), appliquer_modele(), ecrire(), essayer_modele(), lire_modele(), lire_reglages(), lire_types(), ModuleCoupe (+6 more)

### Community 24 - "test_serial_improv_packets.cpp"
Cohesion: 0.14
Nodes (25): AppendChecksum(), BuildInfoResponse(), BuildRPCResponse(), BuildStateResponse(), DecodeWifiCredentials(), PacketBuffer, data, size (+17 more)

### Community 25 - "GUI.cpp"
Cohesion: 0.10
Nodes (13): Display, Added(), Close(), Command(), Connected(), Counting(), Input(), Left() (+5 more)

### Community 26 - "idf.py"
Cohesion: 0.12
Nodes (12): commande_build(), compiler(), environnement_idf(), fork_defs(), garder_variable(), idf_py(), python_idf(), sans_msys() (+4 more)

### Community 27 - "OutputLogic.h"
Cohesion: 0.08
Nodes (25): outputLevel(), outputParsePayload(), OutputPowerOn, Off, On, Restore, outputPowerOnState(), Output (+17 more)

### Community 28 - "SerialImprov.cpp"
Cohesion: 0.10
Nodes (24): handleImprovPacket(), ImprovPacketByte, Length, PacketType, RPC_CommandType, Version, ImprovPacketType, Current_State (+16 more)

### Community 29 - "Lanceur de commandes de l'annuaire"
Cohesion: 0.16
Nodes (11): Lanceur, Occupe, attendre(), pid_vivant(), py(), TestLanceur, Faux d'appareil fidèle au vrai, A1 : Noyau (registre, lanceur, serveur, accès local) (+3 more)

### Community 31 - "permissions"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 32 - "string()"
Cohesion: 0.12
Nodes (20): bracketed(), Credentials, given, pass, url, user, fromParts(), isUrl() (+12 more)

### Community 33 - "devices/+page.svelte"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 34 - "test_migration.cpp"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 35 - "PowerMonitor.cpp"
Cohesion: 0.10
Nodes (20): cmd(), Loop(), SerialReport(), Setup(), Loop(), Setup(), Loop(), pub() (+12 more)

### Community 36 - "check_stack_allocations.py"
Cohesion: 0.11
Nodes (12): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size() (+4 more)

### Community 37 - "test_ksensor.cpp"
Cohesion: 0.18
Nodes (23): acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16(), assertAcceleration(), assertEmpty() (+15 more)

### Community 38 - "test_ahtx0.cpp"
Cohesion: 0.09
Nodes (17): busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration(), sendSensorDiscovery() (+9 more)

### Community 39 - "Battery.cpp"
Cohesion: 0.12
Nodes (16): adcMilliVolts(), enabled(), Gauge, AXP192, BQ27220, leadAcidPercent(), liIonPercent(), refresh() (+8 more)

### Community 40 - "mqtt.cpp"
Cohesion: 0.14
Nodes (16): slugify(), SendDiscovery(), SendDiscovery(), announce(), chipModel(), commonDiscovery(), sendBinarySensorDiscovery(), sendButtonDiscovery() (+8 more)

### Community 41 - "steps"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 42 - "with"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 43 - "LED"
Cohesion: 0.13
Nodes (11): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+3 more)

### Community 44 - ".github/release-drafter.yml"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 45 - "with"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 46 - "flash.py"
Cohesion: 0.12
Nodes (6): ServeurUnique, FauxModule, do_GET(), do_POST(), repondre(), TestFlash

### Community 47 - "cpp.ts"
Cohesion: 0.12
Nodes (21): vite, vite@^8.0.16, Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats (+13 more)

### Community 48 - "hardware/+page.svelte"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 49 - "steps"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 50 - "Accès de l'annuaire (jeton, origine)"
Cohesion: 0.13
Nodes (5): Acces, est_local(), ips_reseau(), _port(), TestMain

### Community 51 - "Etiquettes QR des modules"
Cohesion: 0.14
Nodes (20): Etiquettes QR de Tasmota (seuils de lisibilite), Journaux de build rangés dans build/<env>/, Plan annuaire des outils (port 7610), Commit commun A2 et A3 : tuile Module et page Plans (étape ouverte), A3 : banc test_annuaire_plans (mêmes chiffres que le README), A3 : Progression des plans, A4 : Bancs et relecture, Améliorations restantes (+12 more)

### Community 52 - "CommandPalette.svelte"
Cohesion: 0.16
Nodes (21): advance(), onFindKey(), startFind(), tagFingerprint(), Device, unstableId(), Candidate, FOLLOW (+13 more)

### Community 53 - "DataTable.svelte"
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

### Community 54 - "BleFingerprint.cpp"
Cohesion: 0.11
Nodes (6): ble_ll_resolv_rpa(), BleFingerprint::BleFingerprint(), bt_encrypt_be(), queryBackoffMs(), getNowMs(), startsWith()

### Community 55 - "Advert"
Cohesion: 0.10
Nodes (8): addrEq(), Advert, addr, data, eventType, len, rssi, svcDataWidth()

### Community 56 - "Network.cpp"
Cohesion: 0.09
Nodes (3): bssid(), hostname(), macAddress()

### Community 57 - "flawfinder"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 58 - "module.py"
Cohesion: 0.16
Nodes (20): page.html (page de l'annuaire), ACTIONS (les cinq actions de module), Bouton Annuler (POST /repond non), appel (fetch JSON, POST avec X-Annuaire), Bouton Appliquer (POST /repond oui), Bouton Arrêter (POST /arrete après confirmation), boutons, chargeModules (+12 more)

### Community 59 - "main/Settings.h"
Cohesion: 0.15
Nodes (11): checkForUpdates(), firmwareUpdate(), getFirmwareUrl(), getVersionMarker(), giveUp(), headEvent(), Loop(), Setup() (+3 more)

### Community 60 - "steps"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 61 - "Reprises des depots voisins (Tasmota, WL"
Cohesion: 0.12
Nodes (20): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), ACL du broker : espresense/# absent des droits des cartes, Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils (+12 more)

### Community 62 - "masquer()"
Cohesion: 0.16
Nodes (5): charger_valeurs(), ecrire_valeur(), masquer(), resoudre(), TestSecrets

### Community 63 - "stores.ts"
Cohesion: 0.16
Nodes (18): options, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, okJson(), PaletteState (+10 more)

### Community 64 - "benchmark_rssi.py"
Cohesion: 0.17
Nodes (8): git(), main(), proteges(), valeurs_connues(), build_filters(), calibration(), evaluate(), traces()

### Community 65 - "AdaptivePercentileRSSI"
Cohesion: 0.11
Nodes (19): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+11 more)

### Community 66 - "ha-discovery.yml"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 67 - "cstring"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 68 - "LED.cpp"
Cohesion: 0.18
Nodes (15): Command(), Connected(), ConnectToWifi(), Count(), Counting(), findBulb(), indexOf(), Motion() (+7 more)

### Community 69 - "Settings.cpp"
Cohesion: 0.14
Nodes (12): Param, board, init, max, min, name, onDisk, options (+4 more)

### Community 70 - "Memory : idees deja essayees (heap)"
Cohesion: 0.13
Nodes (18): Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN (+10 more)

### Community 71 - "SensirionSCD30.cpp"
Cohesion: 0.16
Nodes (12): command(), crc(), decode(), Loop(), readWords(), Request, Poll, ReadMeasurement (+4 more)

### Community 72 - "Cenv"
Cohesion: 0.20
Nodes (5): nom_sauvegarde(), purger(), sauvegarder(), creer(), TestSauvegarde

### Community 73 - "TemplateImport.svelte"
Cohesion: 0.16
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 74 - "test_migration.cpp"
Cohesion: 0.16
Nodes (11): connectToMqtt(), loop(), loopTask(), onAdvert(), reconnect(), reportBuffer(), reportDevice(), reportLoop() (+3 more)

### Community 75 - "steps"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 76 - "env"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 77 - "Addressable"
Cohesion: 0.16
Nodes (7): Addressable, cnt, pin, strip, type, getStripConfig(), scale()

### Community 78 - "test_heap_watchdog.cpp"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 79 - "@playwright/test"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 80 - ".github/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 81 - "workflows/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 82 - "stack-usage.yml"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 83 - "SinglePWM.cpp"
Cohesion: 0.17
Nodes (5): SinglePWM, inited, inverted, pin, SinglePWM::SinglePWM()

### Community 84 - "Registre de l'annuaire"
Cohesion: 0.19
Nodes (3): commande(), modules(), TestRegistre

### Community 85 - "Command /commite (fork commit and push r"
Cohesion: 0.18
Nodes (15): Agent analyste-journaux-build (read-only build log analyst), Agent local memory (memory: local, facts with proof, no secrets), Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master (+7 more)

### Community 86 - "TESTING.md (CI gates, host tests, HIL, c"
Cohesion: 0.18
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), README.md (ESPresense project overview), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker) (+7 more)

### Community 87 - "BleFingerprint.cpp"
Cohesion: 0.22
Nodes (5): hexStr(), kebabify(), prefixExists(), beaconUuid(), requestData()

### Community 88 - "with"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 89 - "cleanup"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 90 - "parseBleSensorServiceData()"
Cohesion: 0.23
Nodes (12): parseBleSensorServiceData(), assertEmpty(), test_alternate_encodings_and_first_channel(), test_documented_v1_example(), test_documented_v2_example(), test_mixed_v2_objects(), test_rejects_bad_v1_and_encrypted_service(), test_rejects_bad_v2_without_partial_readings() (+4 more)

### Community 91 - "BUILDING.md (ESP-IDF build, UI, releases"
Cohesion: 0.19
Nodes (14): Frequent ESP-IDF build/flash failure causes catalogue, BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Web UI build (npm run build, Node 22+, committed ui_*.h headers), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector) (+6 more)

### Community 92 - "flash.py"
Cohesion: 0.18
Nodes (4): main(), attendre(), TestRegleParLeLanceur, open_port()

### Community 93 - "Client"
Cohesion: 0.23
Nodes (6): addrStr(), Client, conn, StopScan(), waitPending(), requestData()

### Community 94 - "Settings.cpp"
Cohesion: 0.22
Nodes (10): setup(), put(), migrateI2cBus(), migrateMqttUrl(), migrateSettings(), MigrationDefaults, legacyRxAdjRssi, v4I2cScl (+2 more)

### Community 95 - "millis()"
Cohesion: 0.22
Nodes (13): cmd16(), crc8(), detectSHT3x(), detectSHT4x(), Kind, NONE, SHT3X, SHT4X (+5 more)

### Community 96 - "Outputs.cpp"
Cohesion: 0.22
Nodes (7): Command(), ConnectToWifi(), live(), Loop(), publish(), SendDiscovery(), SendOnline()

### Community 97 - "build_timestamp.cpp"
Cohesion: 0.15
Nodes (10): default, description, required, docs_ref, inputs, getBuildTimestamp(), app0Partition(), sendTelemetry() (+2 more)

### Community 98 - "AdaptivePercentileRSSI"
Cohesion: 0.30
Nodes (4): constrain(), millis(), average_interval_over_window(), two_sample_example()

### Community 99 - "AdaptivePercentileRSSI"
Cohesion: 0.32
Nodes (10): central90Width(), follows_a_gradual_change(), gap_discards_old_estimate_across_millis_rollover(), noisy_links_follow_a_persistent_step(), observe(), promoted_fingerprint_keeps_estimate_and_continues_independently(), repeated_stationary_observations_reduce_distance_jitter(), short_burst_cannot_shrink_a_full_ring_below_its_live_count() (+2 more)

### Community 100 - "updates"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 101 - "parseBleSensorManufacturerData()"
Cohesion: 0.29
Nodes (10): parseBleSensorManufacturerData(), assertEmpty(), test_dispatch_and_missing_fields(), test_invalid_fields_reject_entire_frame(), test_ksensor_axes_and_system_percentage_dispatch(), test_ksensor_dispatch_preserves_eddystone_frames(), test_new_advertisements_do_not_reuse_previous_readings(), test_truncated_frames_never_return_partial_readings() (+2 more)

### Community 102 - "util.h"
Cohesion: 0.16
Nodes (8): ConnectToWifi(), GetRole(), indexOf(), Role, Button, Motion, Switch, SendOnline()

### Community 103 - "ControlType"
Cohesion: 0.14
Nodes (10): Addressable::Addressable(), ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status (+2 more)

### Community 104 - "test_tele_json.cpp"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 105 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.18
Nodes (14): Leçons du dépôt ESPresense, MAC, IP et noms d'hôte seulement dans secrets/, Copie entre dépôts qui écrase un fichier, En-têtes UI régénérés : version de l'amont, Exclusion de secrets/ propre à chaque clone, Fichiers temporaires graphify : suppression après vérification, core.hooksPath toujours relatif, Identité noreply avant le premier push public (+6 more)

### Community 106 - "AGENTS.md (repo guidelines for agents)"
Cohesion: 0.21
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), BLE_AXIS compile flag (acceleration off by default, 8 bytes per fingerprint) (+2 more)

### Community 107 - "Conception du squelette du fork ESPresen"
Cohesion: 0.15
Nodes (7): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent diagnostic-synchro-fork, Agent preparateur-push, Synchro du fork (hook verifie_synchro_fork.sh)

### Community 108 - "util.h"
Cohesion: 0.22
Nodes (9): beaconMajor(), beaconMinor(), Command(), Loop(), onConnect(), SendDiscovery(), Setup(), sendConfig() (+1 more)

### Community 109 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.24
Nodes (12): Journal du module de la cuisine, Écoute MQTT de 60 s en lecture seule, Flash par câble : démarrage sans adresse, Wi-Fi à donner, Flash par URL : version non vérifiable, regle : réponse Annuler, regle : réglages changés, mots de passe envoyés, regle : rien à changer, Sauvegarde manuelle de la configuration (+4 more)

### Community 110 - "network/+page.svelte"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 111 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 112 - "AdaptivePercentileRSSI"
Cohesion: 0.23
Nodes (3): rssiToDistance(), known_points(), matches_pow10()

### Community 114 - "Tests Playwright de l'UI ESPresense (REA"
Cohesion: 0.21
Nodes (11): A1 Firmware : define QR_TEXTE et page UI, ui/src/app.html (gabarit SvelteKit), Cles localStorage theme et darkMode, Placeholders %sveltekit.head%, %sveltekit.body%, %sveltekit.assets%, Script inline d'initialisation du theme clair/sombre, Tests Playwright de l'UI ESPresense (README), Couverture actuelle et TODO (Settings, navigation, mode sombre, WebSocket), data-table.spec.ts : composant DataTable (tri, filtre, lignes, etats vides) (+3 more)

### Community 115 - "Conception du squelette du fork ESPresen"
Cohesion: 0.24
Nodes (7): Action compile (rejoue build.sh avec FORK_DEFS), Action flash (cable puis voie URL de mise a jour), Fichier .cenv (INI : [module], [compilation], [reglages], [wifi]), FIRMWARE sert a l'URL de mise a jour automatique (Updater.cpp), fork_envs.cmake et FORK_DEFS (une ligne d'include dans envs.cmake), journal.md par module (une ligne par action, sans secret), Outil de module outils_espresense/module.py (CLI)

### Community 116 - "AdaptivePercentileRSSI"
Cohesion: 0.33
Nodes (6): full_buffer_fits_scratch(), instances_do_not_share_state(), matches_reference_and_rejects_outliers(), reference(), set_window_on_empty_buffer_is_safe(), shrinking_window_drops_old_readings()

### Community 117 - "test_cse7766.cpp"
Cohesion: 0.33
Nodes (7): cse24(), cseDecode(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 118 - "millis()"
Cohesion: 0.27
Nodes (9): compensateH(), compensateP(), compensateT(), Loop(), readCalibration(), SendDiscovery(), SerialReport(), Setup() (+1 more)

### Community 119 - "Input"
Cohesion: 0.18
Nodes (10): Input, index, inverted, last, lastMillis, name, pin, pull (+2 more)

### Community 120 - "millis()"
Cohesion: 0.29
Nodes (9): calculateLux(), Loop(), readChannels(), readLuminosity(), readWord(), SendDiscovery(), SerialReport(), setGain() (+1 more)

### Community 121 - "module.py"
Cohesion: 0.20
Nodes (7): Guide de l'annuaire des outils, Données sous LOCALAPPDATA outils_espresense, Lancement par python -m outils_espresense.annuaire, Onglet Outils, tuile Module, Onglet Plans, Second lancement et port occupé (codes 0 et 1), Aiguillage de la documentation (INDEX.md)

### Community 123 - "scripts"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 124 - "Regles de l'amont (AGENTS.md)"
Cohesion: 0.20
Nodes (7): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Binaire sous 1920 Ko (app0/app1 0x1E0000), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), FORK_DEFS et cache CMake (-DFORK_DEFS= pour les retirer)

### Community 125 - "bug_report.yml"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 126 - "Settings.cpp"
Cohesion: 0.27
Nodes (5): apply(), findParam(), serializeBoard(), spec(), templatable()

### Community 127 - "Battery.cpp"
Cohesion: 0.36
Nodes (7): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte()

### Community 128 - "millis()"
Cohesion: 0.31
Nodes (8): computeB5(), Loop(), readCalibration(), readRawPressure(), readRawTemperature(), readSensor(), SerialReport(), Setup()

### Community 129 - "Settings.cpp"
Cohesion: 0.44
Nodes (7): find(), formValue(), getHandler(), postHandler(), sendJson(), sendText(), uriPath()

### Community 130 - "parseTeltonikaEye()"
Cohesion: 0.31
Nodes (7): parseTeltonikaEye(), test_battery_only(), test_low_battery_without_voltage(), test_negative_temperature(), test_rejects_other_frames(), test_truncated_field_is_not_read(), test_wiki_example_all_sensors()

### Community 131 - "Support tiers (Tier 1, Tier 2, help want"
Cohesion: 0.22
Nodes (10): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S31 preview target draft PR (#2571), ESP32-S3 Tier 1 (+2 more)

### Community 132 - "PinSelect.svelte"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 133 - "string()"
Cohesion: 0.31
Nodes (7): hexStrRev(), hextob(), hextostr(), lower(), ltrim(), normalizeWordSeparators(), rtrim()

### Community 134 - "Compiler et flasher ESPresense sous Wind"
Cohesion: 0.25
Nodes (9): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine, Mesures du premier build esp32s3 (36 min, 1 551 264 octets), Piege : sdkconfig deja present masque sdkconfig.defaults* (+1 more)

### Community 135 - "Conception du squelette du fork ESPresen"
Cohesion: 0.25
Nodes (8): Conception du squelette du fork ESPresense, Arborescence du fork (modules/, outils_espresense/, outils_docs/, secrets/, tasks/), Buts du squelette (module depuis un seul .cenv, synchro amont, aucun secret), Compte MQTT espresense a creer sur le broker, Lieux de la maison (codes Tasmota : etage2, rdc, cave, garage, bureau, jardin), Journal du module : miroir TCP port 6053 (pas de syslog), Plans a ouvrir (socle-depot, outil-module, module-cuisine, annuaire, ...), Premier module : ESP32-S3 16 Mo / 8 Mo PSRAM sur COM9 (CH343)

### Community 136 - "rssi.h"
Cohesion: 0.25
Nodes (3): eddystone1mRssi(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference()

### Community 137 - "test_native_ble_axis_disabled/test_main."
Cohesion: 0.22
Nodes (4): HasAxes, HasAxes<T, std::void_t<decltype(T::accelX)>>, test_legacy_axes_do_not_prevent_voltage_temperature(), test_v2_axes_and_battery_metadata()

### Community 138 - "feature_request.yml"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 139 - "millis()"
Cohesion: 0.36
Nodes (7): Loop(), readSensor(), SendDiscovery(), SerialReport(), Setup(), status(), waitIdle()

### Community 140 - "ble_uuid_any_t"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 141 - "Pending"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 142 - "BleFingerprintCollection.cpp"
Cohesion: 0.22
Nodes (8): DeviceConfig, alias, allowConnect, calRssi, id, name, FindDeviceConfig(), FindDeviceConfigByAlias()

### Community 143 - "millis()"
Cohesion: 0.33
Nodes (7): compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 144 - "millis()"
Cohesion: 0.36
Nodes (7): crc8(), Loop(), readWords(), sendCommand(), SendDiscovery(), SerialReport(), Setup()

### Community 146 - "stores.ts"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 147 - "Conception du squelette du fork ESPresen"
Cohesion: 0.25
Nodes (6): Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Action wifi (Improv sur le port), Provisionnement Wi-Fi par Improv serie (SerialImprov.cpp), Reglages en SPIFFS, un fichier par cle (Settings.cpp), Flasher par cable (idf.py flash, esptool erase-flash), Log serie sans redemarrage (DTR et RTS bas, tools/serial_log.py)

### Community 148 - "SpiEthBoard"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 149 - "SensirionSCD30.cpp"
Cohesion: 0.25
Nodes (8): Phase, Busy, Disabled, Idle, MeasurementReply, ReadyReply, Sample, Starting

### Community 150 - "millis()"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 151 - "Format des plans suivis (tasks/plans)"
Cohesion: 0.36
Nodes (8): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan

### Community 152 - "MockWebSocket"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 153 - "Command /commite (fork commit and push r"
Cohesion: 0.33
Nodes (6): Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /fin-de-session (session handover), Mini-export de passation (tasks/export-session-*.md, local only), Command /reprise-session (resumes from the mini-export), Bilan : ce qui a raté (nom d'usine, carte graphify, deux preuves d'A3)

### Community 154 - "Network.cpp"
Cohesion: 0.29
Nodes (5): connect(), ethHasIp(), onEth(), onWifi(), waitForIp()

### Community 155 - "auto_assign.yml"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 156 - "stale.yml"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 157 - "BTHome.h"
Cohesion: 0.67
Nodes (5): integer(), measurement(), objectSize(), parseV1(), parseV2()

### Community 158 - "parseGoveeH5105()"
Cohesion: 0.38
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 159 - "dependencies"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 160 - "EthBoard"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 161 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 162 - "hardware.spec.ts"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 163 - "BleFingerprint::report() adaptive interv"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 164 - "Addressable"
Cohesion: 0.33
Nodes (5): Color, blue, green, red, white

### Community 165 - "Settings.cpp"
Cohesion: 0.53
Nodes (6): onMqttMessage(), setMqttUrl(), exists(), path(), remove(), spurt()

### Community 166 - "test_close.cpp"
Cohesion: 0.47
Nodes (4): nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once()

### Community 167 - "Conception du squelette du fork ESPresen"
Cohesion: 0.40
Nodes (5): Hook pre-commit scripts/git-hooks/pre-commit, Secrets (depot PUBLIC, git-crypt), Action sauvegarde (GET /wifi/*, /json/template, secrets remplaces), GET/POST /json/template (?dry rend le diff), Reference @secret:<nom> vers secrets/valeurs.ini

### Community 168 - "Network.cpp"
Cohesion: 0.40
Nodes (4): dnsIP(), ipToStr(), localIP(), portal()

### Community 169 - "mqtt.cpp"
Cohesion: 0.40
Nodes (4): isOwnDiscovery(), onEvent(), pruneIfStale(), endsWith()

### Community 173 - "Network.cpp"
Cohesion: 0.67
Nodes (3): initEthernet(), installRmii(), installSpiEth()

### Community 174 - "FUNDING.yml"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 175 - "main/CMakeLists.txt (composant main)"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to

## Knowledge Gaps
- **307 isolated node(s):** `name`, `params`, `board`, `init`, `max` (+302 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1258 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **24 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ui/src/app.html (gabarit SvelteKit)` connect `Tests Playwright de l'UI ESPresense (REA` to `#lib`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._
- **What connects `name`, `params`, `board` to the rest of the system?**
  _307 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `index_plans.mjs` be split into smaller, more focused modules?**
  _Cohesion score 0.052884615384615384 - nodes in this community are weakly interconnected._
- **Why does `A1 Firmware : define QR_TEXTE et page UI` connect `Tests Playwright de l'UI ESPresense (REA` to `Conception du squelette du fork ESPresen`, `Etiquettes QR des modules`?**
  _High betweenness centrality (0.197) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Param` (e.g. with `getHandler()` and `postHandler()`) actually correct?**
  _`Param` has 2 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._