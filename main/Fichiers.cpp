#include "Fichiers.h"

#include "Logger.h"
#include "esp_err.h"
#include "esp_littlefs.h"
#include "esp_partition.h"

namespace Fichiers {
namespace {
constexpr const char* LABEL = "fichiers";
bool monte = false;
}  // namespace

void Setup() {
    if (!esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_LITTLEFS, LABEL)) return;
    esp_vfs_littlefs_conf_t conf = {};
    conf.base_path = "/fichiers";
    conf.partition_label = LABEL;
    // Formatage garde : une partition vierge (premier demarrage apres un flash de table) ne se monte pas autrement.
    conf.format_if_mount_failed = true;
    size_t total = 0, utilise = 0;
    esp_err_t err = esp_vfs_littlefs_register(&conf);
    if (err == ESP_OK) err = esp_littlefs_info(LABEL, &total, &utilise);
    if (err != ESP_OK) {
        Log.printf("Fichiers:     montage impossible (%s)\n", esp_err_to_name(err));
        return;
    }
    monte = true;
    Log.printf("Fichiers:     %u Ko libres sur %u Ko\n", (unsigned)((total - utilise) / 1024), (unsigned)(total / 1024));
}

void serializeInfo(JsonObject& root) {
    size_t total = 0, utilise = 0;  // relus a chaque appel : l'espace libre suit les ecritures
    if (!monte || esp_littlefs_info(LABEL, &total, &utilise) != ESP_OK) return;
    JsonObject node = root.createNestedObject(LABEL);
    node["total"] = total;
    node["libre"] = total - utilise;
}
}  // namespace Fichiers
