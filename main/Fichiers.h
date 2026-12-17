#pragma once
#include <ArduinoJson.h>

// Fork fdaubercy : partition « fichiers » (LittleFS) des modules qui ont leur propre table (partitions.csv).
// Montage seul : rien n'y est ecrit, rien n'est fait sans cette partition.
namespace Fichiers {
void Setup();                           // monte sur /fichiers, formate si elle est illisible
void serializeInfo(JsonObject& root);  // "fichiers":{"total":..,"libre":..} en octets, si montee
}  // namespace Fichiers
