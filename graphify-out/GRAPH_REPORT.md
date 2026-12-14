# Graph Report - ESPresense  (2026-12-14)

## Corpus Check
- 329 files · ~163,949 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3536 nodes · 6939 edges · 185 communities (160 shown, 25 thin omitted)
- Extraction: 89% EXTRACTED · 10% INFERRED · 0% AMBIGUOUS · INFERRED: 728 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AdaptivePercentileRSSI
- index_plans.mjs
- CommandPalette.svelte
- test_serial_improv_packets.cpp
- BleFingerprint
- Plan outil-module (sauvegarde, compilati
- Outil de module
- BleFingerprintCollection.cpp
- flash.py
- HttpWebServer.cpp
- package.json
- OutputLogic.h
- module.py
- test_migration.cpp
- Settings.cpp
- string()
- with
- Lanceur de commandes de l'annuaire
- Ble.cpp
- with
- mqtt.cpp
- flash.py
- masquer()
- I2C.cpp
- #lib
- steps
- BleFingerprint.cpp
- millis()
- millis()
- Settings.cpp
- idf.py
- Battery.cpp
- Logger.cpp
- module_http.py
- module.py
- permissions
- Cenv
- Bancs du serveur de l'annuaire
- devices/+page.svelte
- test_migration.cpp
- util.h
- steps
- main/Settings.h
- SensirionSCD30.cpp
- with
- test_ksensor.cpp
- LED
- test_ahtx0.cpp
- .github/release-drafter.yml
- with
- cpp.ts
- test_settings_template.cpp
- hardware/+page.svelte
- Bancs du serveur de l'annuaire
- Conception du squelette du fork ESPresen
- steps
- Registre de l'annuaire
- check_stack_allocations.py
- DataTable.svelte
- LED.cpp
- util.h
- GUI.cpp
- cstring
- flawfinder
- Addressable
- Advert
- Network.cpp
- steps
- module.py
- stores.ts
- ha-discovery.yml
- check_stack_allocations.py
- Accès de l'annuaire (jeton, origine)
- Etiquettes QR des modules
- TemplateImport.svelte
- rssi.h
- steps
- env
- test_heap_watchdog.cpp
- @playwright/test
- regler()
- .github/pr-labeler.yml
- workflows/pr-labeler.yml
- stack-usage.yml
- Client
- Plan outil-module (sauvegarde, compilati
- Plan outil-module (sauvegarde, compilati
- Command /commite (fork commit and push r
- TESTING.md (CI gates, host tests, HIL, c
- with
- cleanup
- millis()
- BUILDING.md (ESP-IDF build, UI, releases
- SinglePWM.cpp
- parseBleSensorServiceData()
- util.h
- Tests Playwright de l'UI ESPresense (REA
- Memory : idees deja essayees (heap)
- updates
- SettingsTemplate.h
- parseBleSensorManufacturerData()
- util.h
- test_tele_json.cpp
- Reprises des depots voisins (Tasmota, WL
- AGENTS.md (repo guidelines for agents)
- util.h
- Conception du squelette du fork ESPresen
- Logger.cpp
- regler()
- network/+page.svelte
- unguarded-xsemaphoretake.yml
- test_cse7766.cpp
- Logger.cpp
- SettingsTemplate.h
- TestMain
- benchmark_rssi.py
- Input
- Bancs du serveur de l'annuaire
- scripts
- Regles de l'amont (AGENTS.md)
- bug_report.yml
- Battery.cpp
- millis()
- millis()
- GUI.cpp
- parseTeltonikaEye()
- millis()
- Support tiers (Tier 1, Tier 2, help want
- PinSelect.svelte
- Compiler et flasher ESPresense sous Wind
- test_native_ble_axis_disabled/test_main.
- feature_request.yml
- ble_uuid_any_t
- Pending
- millis()
- stores.ts
- Conception du squelette du fork ESPresen
- millis()
- ControlType
- SpiEthBoard
- millis()
- SettingsTemplate.h
- MockWebSocket
- Command /commite (fork commit and push r
- Network.cpp
- auto_assign.yml
- stale.yml
- parseGoveeH5105()
- dependencies
- EthBoard
- Reprises des depots voisins (Tasmota, WL
- tsconfig.json
- hardware.spec.ts
- BleFingerprint::report() adaptive interv
- Addressable
- flash.py
- Network.cpp
- Settings.cpp
- SettingsTemplate.h
- Memory : idees deja essayees (heap)
- flash.py
- test_settings_template.cpp
- command-palette.spec.ts
- Network.cpp
- FUNDING.yml
- main/CMakeLists.txt (composant main)
- agent.sh
- build.sh
- flash.sh
- Network.cpp
- test_settings_template.cpp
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
3. `Lanceur` - 44 edges
4. `toStr()` - 43 edges
5. `LED` - 41 edges
6. `Param` - 35 edges
7. `millis()` - 35 edges
8. `Advert` - 34 edges
9. `AdaptivePercentileRSSI` - 30 edges
10. `pub()` - 29 edges

## Surprising Connections (you probably didn't know these)
- `POST : en-tête X-Annuaire et origine locale` --references--> `Acces`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/acces.py
- `Action flash --premier (effacement + flash par cable)` --references--> `flasher_cable()`  [INFERRED]
  outils_docs/guides_outils/module.md → outils_espresense/commun/flash.py
- `Correction : fenêtre de console coupée au milieu d'un caractère UTF-8` --references--> `Lanceur`  [INFERRED]
  tasks/plans/annuaire.md → outils_espresense/annuaire/lanceur.py
- `Correction : env ou action non textuels et Content-Length démesuré` --references--> `cree()`  [INFERRED]
  tasks/plans/annuaire.md → outils_espresense/annuaire/serveur.py
- `Second lancement et port occupé (codes 0 et 1)` --references--> `main()`  [INFERRED]
  outils_docs/guides_outils/annuaire.md → outils_espresense/annuaire/serveur.py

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
- **Genre outil à page : registre, fiche de présence, faux outil et tuile** — outils_espresense_annuaire_registre_outilpage, outils_espresense_annuaire_presence_etat_outils, outils_espresense_annuaire_presence_fiche_vivante, outils_espresense_annuaire_presence_ecrire_fiche, outils_espresense_tests_faux_outil_main, outils_espresense_annuaire_page_rafraichitoutils [INFERRED 0.85]
- **Chaine de protection des secrets du depot public** — claude_secrets, claude_hook_pre_commit, claude_controleur_secrets, docs_superpowers_specs_2026_12_13_squelette_depot_design_reference_secret [INFERRED 0.85]
- **v5 rx_offset_rssi calibration scheme (offset, first-boot migration, alias, templates, companion)** — rssi_calibration_rx_offset_rssi, rssi_calibration_first_boot_migration, rssi_calibration_rx_adj_rssi_alias, rssi_calibration_per_board_template_offsets, rssi_calibration_companion_compat [INFERRED 0.85]
- **Shared never-read-secrets rule across the fork agents** — _claude_agents_analyste_journaux_build, _claude_agents_controleur_secrets, _claude_agents_diagnostic_synchro_fork, _claude_agents_preparateur_push, _claude_agents_verificateur_plans [INFERRED 0.85]
- **Chaîne anti-fuite de secrets du dépôt public** — tasks_plans_socle_depot_a2_git_crypt, tasks_plans_socle_depot_a2_valeurs_ini, tasks_plans_socle_depot_a2_scan_py, tasks_plans_socle_depot_a2_hook_pre_commit, tasks_plans_socle_depot_agent_controleur_secrets, tasks_plans_socle_depot_agent_preparateur_push [INFERRED 0.85]

## Communities (185 total, 25 thin omitted)

### Community 0 - "AdaptivePercentileRSSI"
Cohesion: 0.06
Nodes (42): AdaptivePercentileRSSI, AdaptivePercentileRSSI::AdaptivePercentileRSSI(), count, estimate, head, lastRateCheck, MAX_READINGS, maxReadings (+34 more)

### Community 1 - "index_plans.mjs"
Cohesion: 0.05
Nodes (46): BILAN_DEPUIS, bloc(), blocage(), cellule(), court(), DEBUT, FIN, jour() (+38 more)

### Community 2 - "CommandPalette.svelte"
Cohesion: 0.05
Nodes (61): active, activeKey, advance(), back(), close(), configList, configsReady, current (+53 more)

### Community 3 - "test_serial_improv_packets.cpp"
Cohesion: 0.06
Nodes (49): handleImprovPacket(), ImprovPacketByte, Length, PacketType, RPC_CommandType, Version, ImprovPacketType, Current_State (+41 more)

### Community 4 - "BleFingerprint"
Cohesion: 0.03
Nodes (40): BleFingerprint, adaptivePercentileRSSI, added, address, allowQuery, asRssi, bcnCrc, bcnRssi (+32 more)

### Community 5 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.08
Nodes (59): Format des plans suivis (tasks/plans), Bilan obligatoire a la cloture d'un plan, Familles de plans (socle, outils, firmware, modules, depot), Regle de generation de l'index des plans, Regles de calcul de l'avancement (etapes cochees par action), Regles d'usage : cocher seulement avec preuve, Squelette d'un plan (frontmatter, actions A<n>, Bilan), Mod suivi-plan et extension VS Code fdaubercy.suivi-plan (+51 more)

### Community 6 - "Outil de module"
Cohesion: 0.06
Nodes (35): Action compile (build/<env>/, defines de [compilation]), Action flash --premier (effacement + flash par cable), Action flash par le reseau (binaire servi sur le port 8266), Action regle --mdp (mqtt_user/mqtt_pass par /wifi/main), Action sauvegarde (reglages + modele materiel, secrets en @secret), Action wifi (Improv sur port serie), Adresse du module rangee en secret (adresse_<env>), Carte en USB natif (-cdc) : port qui redemarre et change (+27 more)

### Community 7 - "BleFingerprintCollection.cpp"
Cohesion: 0.06
Nodes (43): AcquireNext(), acquireSlot(), addOrReplace(), AddOrReplaceResult, Added, Failed, Replaced, CleanupOldFingerprints() (+35 more)

### Community 8 - "flash.py"
Cohesion: 0.08
Nodes (22): Outils à page (registre OUTILS_PAGE), dossier_donnees(), dossier_presence(), ecrire_fiche(), _effacer(), etat_outils(), fiche_vivante(), _heure_creation() (+14 more)

### Community 9 - "HttpWebServer.cpp"
Cohesion: 0.11
Nodes (34): catchAllGet(), ChunkWriter, buf, n, ok, req, commonHeaders(), deleteJson() (+26 more)

### Community 10 - "package.json"
Cohesion: 0.06
Nodes (45): chalk, change-case, @gfx/zopfli, jsdom, mime, nodemon, postcss, @rollup/plugin-strip (+37 more)

### Community 11 - "OutputLogic.h"
Cohesion: 0.07
Nodes (32): outputLevel(), outputParsePayload(), OutputPowerOn, Off, On, Restore, outputPowerOnState(), Command() (+24 more)

### Community 12 - "module.py"
Cohesion: 0.11
Nodes (8): main(), _Limites, _nouveau_job(), Occupe, attendre(), TestTuileModule, A1 : Noyau (registre, lanceur, serveur, accès local), open_port()

### Community 13 - "test_migration.cpp"
Cohesion: 0.08
Nodes (28): kebabify(), default, description, required, docs_ref, inputs, app0Partition(), connectToMqtt() (+20 more)

### Community 14 - "Settings.cpp"
Cohesion: 0.09
Nodes (28): add(), apply(), checkbox(), dropdown(), Endpoint, name, params, file() (+20 more)

### Community 15 - "string()"
Cohesion: 0.09
Nodes (27): hexStrRev(), hextob(), hextostr(), lower(), ltrim(), normalizeWordSeparators(), rtrim(), bracketed() (+19 more)

### Community 16 - "with"
Cohesion: 0.05
Nodes (39): permissions, runs-on, steps, CURRENT_UI_PR_BRANCH, jobs, build-ui, name, on (+31 more)

### Community 17 - "Lanceur de commandes de l'annuaire"
Cohesion: 0.14
Nodes (6): _Comptes, Lanceur, attendre(), pid_vivant(), py(), TestLanceur

### Community 18 - "Ble.cpp"
Cohesion: 0.06
Nodes (10): AdvertiseConnectable(), AdvertiseRaw(), ble_gap_event, ble_gatt_chr_def, ble_gatt_svc_def, chr(), ReadPeerIrk(), SetModelNumber() (+2 more)

### Community 19 - "with"
Cohesion: 0.06
Nodes (38): runs-on, steps, strategy, env, GITHUB_TOKEN, HEAD_SHA, IDF_VERSION, jobs (+30 more)

### Community 20 - "mqtt.cpp"
Cohesion: 0.10
Nodes (23): slugify(), SendDiscovery(), getBuildTimestamp(), sendTelemetry(), announce(), chipModel(), commonDiscovery(), isOwnDiscovery() (+15 more)

### Community 21 - "flash.py"
Cohesion: 0.09
Nodes (7): annoncer_url(), flasher_url(), ip_dans_journal(), ip_du_pc(), redemarrer(), ServeurUnique, TestFlash

### Community 22 - "masquer()"
Cohesion: 0.11
Nodes (11): ecrire_adresse(), flasher_cable(), charger_valeurs(), ecrire_valeur(), masquer(), resoudre(), executer(), journaliser() (+3 more)

### Community 23 - "I2C.cpp"
Cohesion: 0.13
Nodes (29): begin(), busHandle(), ConnectToWifi(), delay(), Dev, addr, bus, handle (+21 more)

### Community 24 - "#lib"
Cohesion: 0.09
Nodes (19): svelte, svelte@^5.60.2, displayIcon, IconDef, icons, name, props, Item (+11 more)

### Community 25 - "steps"
Cohesion: 0.06
Nodes (32): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+24 more)

### Community 26 - "BleFingerprint.cpp"
Cohesion: 0.13
Nodes (9): hexStr(), prefixExists(), beaconUuid(), ble_ll_resolv_rpa(), BleFingerprint::BleFingerprint(), bt_encrypt_be(), queryBackoffMs(), getNowMs() (+1 more)

### Community 27 - "millis()"
Cohesion: 0.10
Nodes (23): Loop(), Command(), Loop(), readTemp(), SendDiscovery(), SerialReport(), Loop(), Loop() (+15 more)

### Community 28 - "millis()"
Cohesion: 0.08
Nodes (21): SendDiscovery(), cmd(), SendDiscovery(), SerialReport(), Setup(), SendDiscovery(), SendDiscovery(), SendDiscovery() (+13 more)

### Community 29 - "Settings.cpp"
Cohesion: 0.11
Nodes (20): find(), formValue(), getHandler(), Param, board, init, max, min (+12 more)

### Community 30 - "idf.py"
Cohesion: 0.12
Nodes (12): commande_build(), compiler(), environnement_idf(), fork_defs(), garder_variable(), idf_py(), python_idf(), sans_msys() (+4 more)

### Community 31 - "Battery.cpp"
Cohesion: 0.10
Nodes (17): adcMilliVolts(), enabled(), Gauge, AXP192, BQ27220, leadAcidPercent(), liIonPercent(), refresh() (+9 more)

### Community 32 - "Logger.cpp"
Cohesion: 0.08
Nodes (15): Setup(), applySel(), attach(), SendDiscovery(), Setup(), setupCse(), digitalWrite(), FreeDeleter (+7 more)

### Community 33 - "module_http.py"
Cohesion: 0.15
Nodes (14): Action regle (essai a blanc, diff, confirmation, ecriture), appliquer_modele(), ecrire(), essayer_modele(), lire_modele(), lire_reglages(), lire_types(), ModuleCoupe (+6 more)

### Community 34 - "module.py"
Cohesion: 0.11
Nodes (24): Guide de l'annuaire des outils, Données sous LOCALAPPDATA outils_espresense (consoles, fiches de présence), Chaque commande dans un Job Object Windows, Lancement par python -m outils_espresense.annuaire, Lancement automatique par la tâche VS Code folderOpen, Onglet Outils, tuile Module, Second lancement et port occupé (codes 0 et 1), Aiguillage de la documentation (INDEX.md) (+16 more)

### Community 35 - "permissions"
Cohesion: 0.07
Nodes (29): if, permissions, runs-on, steps, types, types, jobs, claude (+21 more)

### Community 36 - "Cenv"
Cohesion: 0.14
Nodes (7): Cenv, nom_sauvegarde(), purger(), sauvegarder(), FauxModule, creer(), TestSauvegarde

### Community 37 - "Bancs du serveur de l'annuaire"
Cohesion: 0.12
Nodes (3): Base, TestDistant, TestServeur

### Community 38 - "devices/+page.svelte"
Cohesion: 0.08
Nodes (21): cancelEnroll(), enroll(), events, Events, deviceTypes, kebab(), suggestAlias(), columns (+13 more)

### Community 39 - "test_migration.cpp"
Cohesion: 0.20
Nodes (25): a_bus_without_an_address_was_off(), a_failed_i2c_pin_write_is_filled_in_next_boot(), a_failed_write_retries_next_boot(), at(), axp192_checkbox_becomes_the_gauge(), configured(), ethernet_only_node_still_converts(), ethOnly() (+17 more)

### Community 41 - "steps"
Cohesion: 0.07
Nodes (26): CCACHE_DIR, DEVICE, FIRMWARE_ENV, GITHUB_TOKEN, IDF_CCACHE_ENABLE, WIFI_PASSWORD, WIFI_SSID, from_secret (+18 more)

### Community 42 - "main/Settings.h"
Cohesion: 0.12
Nodes (17): onMqttMessage(), setMqttUrl(), exists(), path(), remove(), spurt(), checkForUpdates(), Command() (+9 more)

### Community 43 - "SensirionSCD30.cpp"
Cohesion: 0.10
Nodes (20): command(), crc(), decode(), Loop(), Phase, Busy, Disabled, Idle (+12 more)

### Community 44 - "with"
Cohesion: 0.07
Nodes (26): if, runs-on, steps, jobs, comment-pr-alpha-link, name, on, workflow_run (+18 more)

### Community 45 - "test_ksensor.cpp"
Cohesion: 0.17
Nodes (23): acceleration(), parseKkmServiceData(), parseKSensor(), parseKSensorV2(), parseKSystem(), signed16(), assertAcceleration(), assertEmpty() (+15 more)

### Community 46 - "LED"
Cohesion: 0.12
Nodes (12): LED, brightness, color, controlType, dirty, index, maxBrightness, state (+4 more)

### Community 47 - "test_ahtx0.cpp"
Cohesion: 0.10
Nodes (17): busy_sensor_after_calibration_fails_setup(), calibration_ack_and_calibrated_status_initialize_sensor(), calibration_nack_and_calibrated_status_initialize_sensor(), calibration_nack_without_calibrated_status_fails_setup(), checkSetup(), pickAddress(), reset_failure_skips_calibration(), sendSensorDiscovery() (+9 more)

### Community 48 - ".github/release-drafter.yml"
Cohesion: 0.08
Nodes (25): categories, exclusive, title, type, when, change-template, change-title-escapes, type (+17 more)

### Community 49 - "with"
Cohesion: 0.08
Nodes (25): if, permissions, runs-on, steps, jobs, claude-review, name, on (+17 more)

### Community 50 - "cpp.ts"
Cohesion: 0.12
Nodes (21): vite, vite@^8.0.16, Asset, collectFiles(), walk(), compressAsset(), CompressedOutput, CompressStats (+13 more)

### Community 51 - "test_settings_template.cpp"
Cohesion: 0.17
Nodes (24): esp32Pins(), parse(), test_check_pins_on_stored_values(), test_chip_is_exact_lowercase_name(), test_chip_mismatch_rejected(), test_chip_optional_without_pins(), test_dropdown_index_range_enforced(), test_ethernet_board_template() (+16 more)

### Community 52 - "hardware/+page.svelte"
Cohesion: 0.10
Nodes (21): extraSettings, formParams(), reloadSettingsWithRetry(), saveSettingsWithRetry(), handleSubmit(), inputPinTypes, inputRoles, isSaving (+13 more)

### Community 53 - "Bancs du serveur de l'annuaire"
Cohesion: 0.11
Nodes (10): cree(), do_GET(), do_POST(), outil_demande(), repondre(), jette(), _Serveur, port_libre() (+2 more)

### Community 54 - "Conception du squelette du fork ESPresen"
Cohesion: 0.12
Nodes (20): Hook pre-commit scripts/git-hooks/pre-commit, Secrets (depot PUBLIC, git-crypt), Conception du squelette du fork ESPresense, Action compile (rejoue build.sh avec FORK_DEFS), Action flash (cable puis voie URL de mise a jour), Action sauvegarde (GET /wifi/*, /json/template, secrets remplaces), Arborescence du fork (modules/, outils_espresense/, outils_docs/, secrets/, tasks/), Buts du squelette (module depuis un seul .cenv, synchro amont, aucun secret) (+12 more)

### Community 55 - "steps"
Cohesion: 0.08
Nodes (24): concurrency, group, GH_TOKEN, jobs, update_release_draft, name, on, push (+16 more)

### Community 56 - "Registre de l'annuaire"
Cohesion: 0.13
Nodes (8): Volet Journal de compilation (build_outil.log), Volet Journal de compilation (pre#journal), commande(), journal(), modules(), TestRegistre, Journaux de build rangés dans build/<env>/, A5 : journal de compilation dans la page

### Community 57 - "check_stack_allocations.py"
Cohesion: 0.12
Nodes (8): est_annuaire(), main(), port_valide(), Gestion, main(), parse_args(), serve(), update_progress()

### Community 58 - "DataTable.svelte"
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

### Community 59 - "LED.cpp"
Cohesion: 0.15
Nodes (15): Command(), Connected(), ConnectToWifi(), Count(), Counting(), indexOf(), Motion(), newLed() (+7 more)

### Community 60 - "util.h"
Cohesion: 0.17
Nodes (5): integer(), measurement(), objectSize(), parseV1(), parseV2()

### Community 61 - "GUI.cpp"
Cohesion: 0.13
Nodes (9): Added(), Close(), Command(), Counting(), Input(), Left(), Removed(), Seen() (+1 more)

### Community 62 - "cstring"
Cohesion: 0.14
Nodes (11): buildIBeaconAdv(), iBeaconUuid(), setIBeaconTx(), test_advertisement_carries_any_tx_ref(), test_builds_own_advertisement(), test_parses_uuid(), test_rejects_altbeacon(), test_rejects_other_apple_frame() (+3 more)

### Community 63 - "flawfinder"
Cohesion: 0.09
Nodes (21): name, permissions, runs-on, steps, jobs, flawfinder, name, on (+13 more)

### Community 64 - "Addressable"
Cohesion: 0.13
Nodes (8): Addressable, Addressable::Addressable(), cnt, pin, strip, type, getStripConfig(), scale()

### Community 65 - "Advert"
Cohesion: 0.10
Nodes (8): Advert, addr, data, eventType, len, rssi, svcDataWidth(), onAdvert()

### Community 66 - "Network.cpp"
Cohesion: 0.10
Nodes (3): bssid(), hostname(), macAddress()

### Community 67 - "steps"
Cohesion: 0.10
Nodes (20): jobs, ui-tests, name, on, pull_request, push, workflow_dispatch, paths (+12 more)

### Community 68 - "module.py"
Cohesion: 0.20
Nodes (19): page.html (page de l'annuaire), ACTIONS (les cinq actions de module), Bouton Annuler (POST /repond non), appel (fetch JSON, POST avec X-Annuaire), Bouton Appliquer (POST /repond oui), Bouton Arrêter (POST /arrete après confirmation), boutons, chargeModules (+11 more)

### Community 69 - "stores.ts"
Cohesion: 0.16
Nodes (18): options, applyTheme(), configs, devices, getSystemPrefersDark(), initialValue, okJson(), PaletteState (+10 more)

### Community 70 - "ha-discovery.yml"
Cohesion: 0.10
Nodes (19): runs-on, steps, jobs, discovery, name, on, pull_request, push (+11 more)

### Community 71 - "check_stack_allocations.py"
Cohesion: 0.16
Nodes (8): arrays_in_type(), function_of(), main(), on_stack(), origin(), ref(), scan(), type_size()

### Community 72 - "Accès de l'annuaire (jeton, origine)"
Cohesion: 0.16
Nodes (4): Acces, est_local(), ips_reseau(), _port()

### Community 73 - "Etiquettes QR des modules"
Cohesion: 0.15
Nodes (12): Onglet Plans, plans(), TestPlans, Commit commun A2 et A3 : tuile Module et page Plans, A3 : banc test_annuaire_plans (mêmes chiffres que le README), A3 : Progression des plans, A5 : cache de 5 s pour /plans, plans.mjs et plans.py (progression des plans) (+4 more)

### Community 74 - "TemplateImport.svelte"
Cohesion: 0.16
Nodes (17): apply(), busy, canApply, changes, error, exportTemplate(), preview(), previewedText (+9 more)

### Community 75 - "rssi.h"
Cohesion: 0.14
Nodes (7): eddystone1mRssi(), nextClose(), enters_above_close_and_leaves_below_left(), keeps_state_at_and_between_the_thresholds(), receiver_adjustment_counts_once(), eddystone_converts_without_wrapping(), no_rssi_is_not_a_reference()

### Community 76 - "steps"
Cohesion: 0.11
Nodes (17): AST_GREP_SHA256, AST_GREP_VERSION, jobs, scan, name, on, pull_request, push (+9 more)

### Community 77 - "env"
Cohesion: 0.11
Nodes (17): runs-on, steps, AUTHOR, GH_REPO, GH_TOKEN, PR, jobs, assign (+9 more)

### Community 78 - "test_heap_watchdog.cpp"
Cohesion: 0.22
Nodes (15): HeapTrip, FreeHeap, MaxAlloc, None, heapWatchdogTick(), run(), test_alternating_conditions_still_trip(), test_boundaries_are_exclusive() (+7 more)

### Community 79 - "@playwright/test"
Cohesion: 0.11
Nodes (8): @playwright/test, @playwright/test@^1.65.2, mockConfigs, mockDevices, mockDevices, mockExtraSettings, mockMainSettings, mockWifiNetworks

### Community 80 - "regler()"
Cohesion: 0.22
Nodes (8): lire_cenv(), trouver_cenv(), ecrit(), TestCenv, git(), main(), proteges(), valeurs_connues()

### Community 81 - ".github/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): bug, head-branch, chore, head-branch, enhancement, head-branch, feature, head-branch (+8 more)

### Community 82 - "workflows/pr-labeler.yml"
Cohesion: 0.12
Nodes (16): jobs, pr-labeler, name, on, pull_request_target, permissions, contents, issues (+8 more)

### Community 83 - "stack-usage.yml"
Cohesion: 0.12
Nodes (16): env, IDF_VERSION, jobs, stack-check, name, on, pull_request, push (+8 more)

### Community 84 - "Client"
Cohesion: 0.19
Nodes (7): addrStr(), Client, conn, StopScan(), waitPending(), requestData(), requestData()

### Community 85 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.20
Nodes (16): Journal du module de la cuisine, Écoute MQTT de 60 s en lecture seule, Flash par câble : démarrage sans adresse, Wi-Fi à donner, Flash par URL : version non vérifiable, regle : réponse Annuler, regle : réglages changés, mots de passe envoyés, regle : rien à changer, Sauvegarde manuelle de la configuration (+8 more)

### Community 86 - "Plan outil-module (sauvegarde, compilati"
Cohesion: 0.15
Nodes (16): Leçons du dépôt ESPresense, MAC, IP et noms d'hôte seulement dans secrets/, Copie entre dépôts qui écrase un fichier, En-têtes UI régénérés : version de l'amont, Exclusion de secrets/ propre à chaque clone, Fichiers temporaires graphify : suppression après vérification, core.hooksPath toujours relatif, Identité noreply avant le premier push public (+8 more)

### Community 87 - "Command /commite (fork commit and push r"
Cohesion: 0.18
Nodes (15): Agent analyste-journaux-build (read-only build log analyst), Agent local memory (memory: local, facts with proof, no secrets), Agent controleur-secrets (secret scan before commit/push), git-crypt protected files check (\0GITCRYPT blob header), Secret pattern scan over added lines and whole pushed range, Agent diagnostic-synchro-fork (read-only upstream sync diagnosis), Conflict prediction with git merge-tree against upstream/main, upstream/main (ESPresense/ESPresense) vs fork master (+7 more)

### Community 88 - "TESTING.md (CI gates, host tests, HIL, c"
Cohesion: 0.18
Nodes (15): components/filtering CMakeLists.txt (ESP-IDF component), AdaptivePercentileRSSI.cpp (filtering component source, requires esp_timer), PLATFORM_ROADMAP.md (v5.0.0 platform support stance), Wrong room despite stable XYZ (#2220, companion multi_floor locator), README.md (ESPresense project overview), RSSI_CALIBRATION.md (v5 additive receiver offset spec), ESPresense-companion compatibility (rawRssi, rxAdj derivation, fitting convention), First-boot v4 to v5 settings migration (SettingsMigration.h, v5_migrated marker) (+7 more)

### Community 89 - "with"
Cohesion: 0.12
Nodes (15): runs-on, steps, jobs, dispatch, name, on, release, types (+7 more)

### Community 90 - "cleanup"
Cohesion: 0.12
Nodes (15): if, permissions, runs-on, steps, jobs, cleanup, name, on (+7 more)

### Community 91 - "millis()"
Cohesion: 0.20
Nodes (14): cmd16(), crc8(), detectSHT3x(), detectSHT4x(), Kind, NONE, SHT3X, SHT4X (+6 more)

### Community 92 - "BUILDING.md (ESP-IDF build, UI, releases"
Cohesion: 0.19
Nodes (14): Frequent ESP-IDF build/flash failure causes catalogue, BUILDING.md (ESP-IDF build, UI, releases), build.sh <env> firmware variants and envs.cmake definitions, ESP-IDF v5.4 (v5.4.4) toolchain, Release process (release-drafter, tag push, build.yml, dispatch.yml), Web UI build (npm run build, Node 22+, committed ui_*.h headers), Top-level CMakeLists.txt (ESP-IDF project espresense), FW_ENV cache variable (firmware variant selector) (+6 more)

### Community 93 - "SinglePWM.cpp"
Cohesion: 0.18
Nodes (5): SinglePWM, inited, inverted, pin, SinglePWM::SinglePWM()

### Community 94 - "parseBleSensorServiceData()"
Cohesion: 0.25
Nodes (12): parseBleSensorServiceData(), assertEmpty(), test_alternate_encodings_and_first_channel(), test_documented_v1_example(), test_documented_v2_example(), test_mixed_v2_objects(), test_rejects_bad_v1_and_encrypted_service(), test_rejects_bad_v2_without_partial_readings() (+4 more)

### Community 95 - "util.h"
Cohesion: 0.15
Nodes (8): ConnectToWifi(), GetRole(), indexOf(), Role, Button, Motion, Switch, SendDiscovery()

### Community 96 - "Tests Playwright de l'UI ESPresense (REA"
Cohesion: 0.16
Nodes (14): Etiquettes QR de Tasmota (seuils de lisibilite), Etiquettes QR des modules, A1 Firmware : define QR_TEXTE et page UI, A2 Outil d'impression des etiquettes, ui/src/app.html (gabarit SvelteKit), Cles localStorage theme et darkMode, Placeholders %sveltekit.head%, %sveltekit.body%, %sveltekit.assets%, Script inline d'initialisation du theme clair/sombre (+6 more)

### Community 97 - "Memory : idees deja essayees (heap)"
Cohesion: 0.17
Nodes (13): Memory : idees deja essayees (heap), Plafond d'empreintes BLE (ESP32 classique), budget memoire fixe, Soak HIL de 4 h (#2165 contre nightly #2156), Mesurer le creux de heap avant de retenter (esp_get_minimum_free_heap_size dans /json/tele), Pistes ecartees : TX statiques, OOSEQ_MAX_PBUFS=0, ESP_WIFI_RX_BA_WIN, Non teste : tampons RX statiques 6 vers 4 (3,2 Ko), Vrais transitoires de heap : tampons d'envoi lwIP et mbedTLS (~17 Ko), Etude : Berry dans ESPresense (+5 more)

### Community 98 - "updates"
Cohesion: 0.14
Nodes (13): patterns, github-actions, nuget, ui, patterns, interval, patterns, updates (+5 more)

### Community 99 - "SettingsTemplate.h"
Cohesion: 0.23
Nodes (11): checkPins(), parseTemplate(), pinProblem(), PinRules, adc1, exists, output, reserved (+3 more)

### Community 100 - "parseBleSensorManufacturerData()"
Cohesion: 0.29
Nodes (10): parseBleSensorManufacturerData(), assertEmpty(), test_dispatch_and_missing_fields(), test_invalid_fields_reject_entire_frame(), test_ksensor_axes_and_system_percentage_dispatch(), test_ksensor_dispatch_preserves_eddystone_frames(), test_new_advertisements_do_not_reuse_previous_readings(), test_truncated_frames_never_return_partial_readings() (+2 more)

### Community 101 - "util.h"
Cohesion: 0.20
Nodes (10): beaconMajor(), beaconMinor(), Command(), Loop(), onConnect(), SendDiscovery(), Setup(), deleteConfig() (+2 more)

### Community 102 - "test_tele_json.cpp"
Cohesion: 0.29
Nodes (12): buildTeleJson(), build(), expect_fields(), test_backslash_is_escaped(), test_control_characters_are_escaped(), test_degenerate_buffers(), test_escaping_growth_is_accounted_for(), test_exact_fit_boundary() (+4 more)

### Community 103 - "Reprises des depots voisins (Tasmota, WL"
Cohesion: 0.20
Nodes (14): Reprises des depots voisins (Tasmota, WLED, serveurs-pi), Annuaire d'outils Tasmota (version complete, port 7600), Filtre de masquage sur toute sortie de module (pass, key, token, ssid, mac), Identifier une carte sans reset (DTR et RTS bas), API /json/template (?dry, diff {key, from, to}, sauvegarde), 25 lecons transposables des depots voisins, Modele WLED : annuaire allege, modules.json, profils, Nommage des envs et modules Tasmota et WLED (+6 more)

### Community 104 - "AGENTS.md (repo guidelines for agents)"
Cohesion: 0.21
Nodes (10): AGENTS.md (repo guidelines for agents), HIL pipeline on CrowCI (crow CLI, .crow/*.yml), Flash workflow (tools/flash.sh, serial log, board IP), HIL soak runs (180s PR, 1h push, 4h nightly/soak branch), CODE_OF_CONDUCT.md (Contributor Covenant 2.0), Community impact enforcement ladder (correction, warning, temporary ban, permanent ban), CONTRIBUTING.md (contribution process and product principles), BLE_AXIS compile flag (acceleration off by default, 8 bytes per fingerprint) (+2 more)

### Community 105 - "util.h"
Cohesion: 0.15
Nodes (6): addrEq(), AdvertCallback, Callbacks, Init(), SetCallbacks(), uuidEq()

### Community 106 - "Conception du squelette du fork ESPresen"
Cohesion: 0.15
Nodes (7): CLAUDE.md du fork ESPresense, But du fork (modules de presence BLE par piece), Commits et push (francais sans accents, /commite), Agent controleur-secrets, Agent diagnostic-synchro-fork, Agent preparateur-push, Synchro du fork (hook verifie_synchro_fork.sh)

### Community 107 - "Logger.cpp"
Cohesion: 0.24
Nodes (3): Logger, loggerVprintf(), tcpWrite()

### Community 109 - "network/+page.svelte"
Cohesion: 0.17
Nodes (11): mainSettings, fetchWifiNetworks(), isScanning, mainSettingsData, port, rescan(), s, saveError (+3 more)

### Community 110 - "unguarded-xsemaphoretake.yml"
Cohesion: 0.17
Nodes (11): not, pattern, all, id, language, message, has, note (+3 more)

### Community 111 - "test_cse7766.cpp"
Cohesion: 0.29
Nodes (8): cse24(), cseDecode(), readCse(), frame(), put24(), test_bad_checksum_or_header_rejected(), test_decodes_a_normal_frame(), test_power_overflow_reads_zero_power_and_current()

### Community 112 - "Logger.cpp"
Cohesion: 0.20
Nodes (4): close, runUpdate(), task(), tcpTask()

### Community 113 - "SettingsTemplate.h"
Cohesion: 0.17
Nodes (10): PinFields, settingFromJson(), SettingSpec, max, min, options, pin, pinFields (+2 more)

### Community 115 - "benchmark_rssi.py"
Cohesion: 0.27
Nodes (4): build_filters(), calibration(), evaluate(), traces()

### Community 116 - "Input"
Cohesion: 0.18
Nodes (10): Input, index, inverted, last, lastMillis, name, pin, pull (+2 more)

### Community 118 - "scripts"
Cohesion: 0.18
Nodes (11): scripts, build, build:watch, check, check:watch, dev, preview, screenshots (+3 more)

### Community 119 - "Regles de l'amont (AGENTS.md)"
Cohesion: 0.20
Nodes (7): npm run build dans ui/ regenere main/ui_*.h, Projet ESP-IDF v5.4 pur (ni Arduino ni PlatformIO), Binaire sous 1920 Ko (app0/app1 0x1E0000), Regles de l'amont (AGENTS.md), Tests hote ./test/run.sh (TESTING.md), Compiler un env (export.ps1, IDF_TARGET, idf.py -B build/<env>), FORK_DEFS et cache CMake (-DFORK_DEFS= pour les retirer)

### Community 121 - "bug_report.yml"
Cohesion: 0.20
Nodes (9): description, label, render, body, attributes, type, description, labels (+1 more)

### Community 122 - "Battery.cpp"
Cohesion: 0.36
Nodes (7): BatteryMilliVolts(), Charging(), configure(), Loop(), Read8bit(), SetLDO2(), Write1Byte()

### Community 123 - "millis()"
Cohesion: 0.31
Nodes (8): compensateH(), compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 124 - "millis()"
Cohesion: 0.31
Nodes (8): computeB5(), Loop(), readCalibration(), readRawPressure(), readRawTemperature(), readSensor(), SerialReport(), Setup()

### Community 125 - "GUI.cpp"
Cohesion: 0.29
Nodes (4): Display, Connected(), Status(), Update()

### Community 126 - "parseTeltonikaEye()"
Cohesion: 0.31
Nodes (7): parseTeltonikaEye(), test_battery_only(), test_low_battery_without_voltage(), test_negative_temperature(), test_rejects_other_frames(), test_truncated_field_is_not_read(), test_wiki_example_all_sensors()

### Community 127 - "millis()"
Cohesion: 0.33
Nodes (8): calculateLux(), Loop(), readChannels(), readLuminosity(), readWord(), SerialReport(), setGain(), Setup()

### Community 128 - "Support tiers (Tier 1, Tier 2, help want"
Cohesion: 0.22
Nodes (10): ESP32-C3 boot loop (#2244) root cause and fix, ESP32 (original) Tier 1 flagship, ESP32-C2, H2 and P4 not on roadmap, ESP32-C3 Tier 1 (silicon v1.1 ROM change, IDF 5.4.4), ESP32-C5 help wanted (needs IDF >= 5.5 and memory reduction), ESP32-C6 Tier 1 (native support from ESP-IDF rewrite), ESP32-S31 preview target draft PR (#2571), ESP32-S3 Tier 1 (+2 more)

### Community 129 - "PinSelect.svelte"
Cohesion: 0.22
Nodes (7): Props, selected, stray, unset(), usable, { value = $bindable(), fallback = -1, name, label, input = false, analog = false, onchange, class: cls = 'w-auto' }, hardwareSettings

### Community 130 - "Compiler et flasher ESPresense sous Wind"
Cohesion: 0.25
Nodes (9): Build et flash sous Windows (ESP-IDF 5.4.4, PowerShell), Compiler et flasher ESPresense sous Windows (ESP-IDF 5.4.4), Piege : antivirus, exclusions Defender (C:\esp, .espressif, build\), Piege : idf_tools.py et install.ps1 refusent Git Bash, Installation ESP-IDF v5.4.4 (C:\esp, install.ps1 esp32,esp32s3), Piege : journal de build dans build/<env>/, jamais a la racine, Mesures du premier build esp32s3 (36 min, 1 551 264 octets), Piege : sdkconfig deja present masque sdkconfig.defaults* (+1 more)

### Community 131 - "test_native_ble_axis_disabled/test_main."
Cohesion: 0.22
Nodes (4): HasAxes, HasAxes<T, std::void_t<decltype(T::accelX)>>, test_legacy_axes_do_not_prevent_voltage_temperature(), test_v2_axes_and_battery_metadata()

### Community 132 - "feature_request.yml"
Cohesion: 0.22
Nodes (8): description, label, body, attributes, type, description, labels, name

### Community 133 - "ble_uuid_any_t"
Cohesion: 0.28
Nodes (5): uuid128(), uuid16(), uuidFrom(), uuidStr(), uuidWidth()

### Community 134 - "Pending"
Cohesion: 0.22
Nodes (8): Pending, client, endHandle, sem, startHandle, status, valHandle, value

### Community 135 - "millis()"
Cohesion: 0.33
Nodes (7): compensateP(), compensateT(), Loop(), readCalibration(), SerialReport(), Setup(), takeForcedMeasurement()

### Community 136 - "stores.ts"
Cohesion: 0.25
Nodes (6): @sveltejs/kit, @testing-library/svelte, vitest, @sveltejs/kit@^3.5.0, @testing-library/svelte@^5.3.1, vitest@^5.1.2

### Community 137 - "Conception du squelette du fork ESPresen"
Cohesion: 0.25
Nodes (6): Action regle (POST ?dry, diff, POST reel, /wifi/main pour mots de passe), Action wifi (Improv sur le port), Provisionnement Wi-Fi par Improv serie (SerialImprov.cpp), Reglages en SPIFFS, un fichier par cle (Settings.cpp), Flasher par cable (idf.py flash, esptool erase-flash), Log serie sans redemarrage (DTR et RTS bas, tools/serial_log.py)

### Community 138 - "millis()"
Cohesion: 0.43
Nodes (6): Loop(), readSensor(), SerialReport(), Setup(), status(), waitIdle()

### Community 139 - "ControlType"
Cohesion: 0.25
Nodes (7): ControlType, Control_Type_Count, Control_Type_Motion, Control_Type_MQTT, Control_Type_None, Control_Type_Output, Control_Type_Status

### Community 140 - "SpiEthBoard"
Cohesion: 0.25
Nodes (8): SpiEthBoard, cs, intr, mhz, miso, mosi, rst, sclk

### Community 141 - "millis()"
Cohesion: 0.43
Nodes (6): crc8(), Loop(), readWords(), sendCommand(), SerialReport(), Setup()

### Community 142 - "SettingsTemplate.h"
Cohesion: 0.25
Nodes (8): SettingType, Bool, Dropdown, Float, Int, Json, Password, String

### Community 143 - "MockWebSocket"
Cohesion: 0.25
Nodes (3): mockDeviceConfigs, mockEvents, MockWebSocket

### Community 144 - "Command /commite (fork commit and push r"
Cohesion: 0.33
Nodes (6): Agent verificateur-plans (plan proof auditor), tasks/plans/*.md plan format and tasks/README.md index, Command /fin-de-session (session handover), Mini-export de passation (tasks/export-session-*.md, local only), Command /reprise-session (resumes from the mini-export), Bilan : ce qui a raté (nom d'usine, carte graphify, deux preuves d'A3)

### Community 145 - "Network.cpp"
Cohesion: 0.29
Nodes (5): connect(), ethHasIp(), onEth(), onWifi(), waitForIp()

### Community 146 - "auto_assign.yml"
Cohesion: 0.29
Nodes (6): addAssignees, addReviewers, numberOfAssignees, numberOfReviewers, reviewers, skipKeywords

### Community 147 - "stale.yml"
Cohesion: 0.29
Nodes (6): closeComment, daysUntilClose, daysUntilStale, exemptLabels, markComment, staleLabel

### Community 148 - "parseGoveeH5105()"
Cohesion: 0.38
Nodes (4): parseGoveeH5105(), test_captured_packets(), test_rejects_malformed_and_other_devices(), test_sign_zero_and_error()

### Community 149 - "dependencies"
Cohesion: 0.29
Nodes (6): dependencies, bblanchon/arduinojson, espressif/ds18b20, espressif/led_strip, espressif/onewire_bus, idf

### Community 150 - "EthBoard"
Cohesion: 0.29
Nodes (7): EthBoard, addr, clkOut, mdc, mdio, phy, power

### Community 151 - "Reprises des depots voisins (Tasmota, WL"
Cohesion: 0.29
Nodes (6): ACL du broker : espresense/# absent des droits des cartes, Topics MQTT publies par un module ESPresense, Syslog Tasmota et miroir TCP 6053 d'ESPresense, Journaux des modules vers le serveur syslog, A1 Relais TCP 6053 vers syslog UDP, A2 Recepteur syslog

### Community 152 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): $app/tsconfig, compilerOptions, sourceMap, strict, extends, include

### Community 153 - "hardware.spec.ts"
Cohesion: 0.43
Nodes (5): item(), mockHardwareSettings, pinOf(), pinRow(), typeOf()

### Community 154 - "BleFingerprint::report() adaptive interv"
Cohesion: 0.40
Nodes (5): adaptive_reporting_plan.md (v4 quantized divisor reporting plan), NTP-synchronized time source (gettimeofday, ms since epoch), Quantized power-of-2 divisor shrinking interval with movement, BleFingerprint::report() adaptive interval logic, Per-fingerprint time slot (djb2 hash of id) spreading report load

### Community 155 - "Addressable"
Cohesion: 0.33
Nodes (5): Color, blue, green, red, white

### Community 157 - "Network.cpp"
Cohesion: 0.40
Nodes (4): dnsIP(), ipToStr(), localIP(), portal()

### Community 158 - "Settings.cpp"
Cohesion: 0.40
Nodes (5): Command(), ConnectToWifi(), clampRssi(), toFloat(), rssi_settings_clamp_instead_of_wrapping()

### Community 159 - "SettingsTemplate.h"
Cohesion: 0.40
Nodes (5): PinUse, Analog, Input, None, Output

### Community 160 - "Memory : idees deja essayees (heap)"
Cohesion: 0.50
Nodes (5): Materiel des modules (README), Carte ESP32-S3 QFN56 16 Mo flash, 8 Mo PSRAM, CH343 sur COM9, Table de partitions amont : 4 Mo utilises (partitions_singleapp.csv), Outil de partitions, A1 Import de l'outil de partitions de Tasmota

### Community 161 - "flash.py"
Cohesion: 0.60
Nodes (3): do_GET(), do_POST(), repondre()

### Community 162 - "test_settings_template.cpp"
Cohesion: 0.40
Nodes (4): Result, changes, err, ok

### Community 164 - "Network.cpp"
Cohesion: 0.67
Nodes (3): initEthernet(), installRmii(), installSpiEth()

### Community 165 - "FUNDING.yml"
Cohesion: 0.50
Nodes (3): github, ko_fi, patreon

### Community 166 - "main/CMakeLists.txt (composant main)"
Cohesion: 0.50
Nodes (4): main/CMakeLists.txt (composant main), BUILD_TIMESTAMP (build_timestamp_value.h), FW_DEFS (target_compile_definitions du composant), idf_component_register et REQUIRES du composant main

## Ambiguous Edges - Review These
- `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` → `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`  [AMBIGUOUS]
  DEBUGGING_FREERTOS.md · relation: conceptually_related_to

## Knowledge Gaps
- **303 isolated node(s):** `adaptivePercentileRSSI`, `added`, `address`, `allowQuery`, `asRssi` (+298 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 1275 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **25 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `string()` connect `string()` to `test_serial_improv_packets.cpp`, `BleFingerprint`, `ble_uuid_any_t`, `Pending`, `BleFingerprintCollection.cpp`, `HttpWebServer.cpp`, `OutputLogic.h`, `test_migration.cpp`, `Settings.cpp`, `Network.cpp`, `Ble.cpp`, `mqtt.cpp`, `I2C.cpp`, `BleFingerprint.cpp`, `millis()`, `millis()`, `Network.cpp`, `Settings.cpp`, `Battery.cpp`, `Logger.cpp`, `Settings.cpp`, `test_settings_template.cpp`, `test_migration.cpp`, `util.h`, `main/Settings.h`, `Network.cpp`, `LED`, `test_ahtx0.cpp`, `test_settings_template.cpp`, `LED.cpp`, `util.h`, `GUI.cpp`, `Advert`, `Network.cpp`, `Client`, `SinglePWM.cpp`, `util.h`, `SettingsTemplate.h`, `util.h`, `test_tele_json.cpp`, `util.h`, `Logger.cpp`, `SettingsTemplate.h`, `Input`, `util.h`?**
  _High betweenness centrality (0.203) - this node is a cross-community bridge._
- **Are the 13 inferred relationships involving `Lanceur` (e.g. with `Données sous LOCALAPPDATA outils_espresense (consoles, fiches de présence)` and `Chaque commande dans un Job Object Windows`) actually correct?**
  _`Lanceur` has 13 INFERRED edges - model-reasoned connections that need verification._
- **What connects `adaptivePercentileRSSI`, `added`, `address` to the rest of the system?**
  _303 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `AdaptivePercentileRSSI` be split into smaller, more focused modules?**
  _Cohesion score 0.06103286384976526 - nodes in this community are weakly interconnected._
- **Why does `ui/src/app.html (gabarit SvelteKit)` connect `Tests Playwright de l'UI ESPresense (REA` to `#lib`?**
  _High betweenness centrality (0.188) - this node is a cross-community bridge._
- **Are the 41 inferred relationships involving `toStr()` (e.g. with `Loop()` and `SerialReport()`) actually correct?**
  _`toStr()` has 41 INFERRED edges - model-reasoned connections that need verification._

### Low-confidence Hints
_AMBIGUOUS edges — the extractor was unsure. Verify before acting on these._

- **What is the exact relationship between `MCUXpresso + OpenOCD + J-Link FreeRTOS task list debug setup (PlatformIO paths)` and `v5.0.0 build system: pure ESP-IDF, platformio.ini dropped`?**
  _Edge tagged AMBIGUOUS (relation: conceptually_related_to) - confidence is low._