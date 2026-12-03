// vendor/simdjson_msgpack.cpp, compiled with the configuration of
// src/fastsimdjson.cpp. Python.h starts with pyconfig.h, which defines
// _REENTRANT where Python has threads (not under Pyodide); simdjson then
// defines SIMDJSON_THREADS_ENABLED, which changes the layout of classes such
// as ondemand::document_stream. Every file of the module must agree on it.
#include <pyconfig.h>

#include "simdjson_msgpack.cpp"
