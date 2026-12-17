#include "Fichiers.h"

#include "Logger.h"
#include "esp_err.h"
#include "esp_littlefs.h"
#include "esp_partition.h"

namespace Fichiers {
namespace {
constexpr const char* LABEL = "fichiers";
// shortcut: releves une fois au montage, a relire a chaque appel le jour ou le firmware ecrit dans la partition.
size_t total = 0, utilise = 0;
}  // namespace

void Setup() {
    if (!esp_partition_find_first(ESP_PARTITION_TYPE_DATA, ESP_PARTITION_SUBTYPE_DATA_LITTLEFS, LABEL)) return;
    esp_vfs_littlefs_conf_t conf = {};
    conf.base_path = "/fichiers";
    conf.partition_label = LABEL;
    conf.format_if_mount_failed = true;
    esp_err_t err = esp_vfs_littlefs_register(&conf);
    if (err == ESP_OK) err = esp_littlefs_info(LABEL, &total, &utilise);
    if (err != ESP_OK) {
        total = 0;
        Log.printf("Fichiers:     montage impossible (%s)\n", esp_err_to_name(err));
        return;
    }
    Log.printf("Fichiers:     %u Ko libres sur %u Ko\n", (unsigned)((total - utilise) / 1024), (unsigned)(total / 1024));
}

void serializeInfo(JsonObject& root) {
    if (!total) return;
    JsonObject node = root.createNestedObject(LABEL);
    node["total"] = total;
    node["libre"] = total - utilise;
}
}  // namespace Fichiers
