// vendor/simdjson_msgpack.cpp, compiled with the configuration of
// src/fastsimdjson.cpp. Python.h starts with pyconfig.h, which defines
// _REENTRANT on some systems (macOS); simdjson then defines
// SIMDJSON_THREADS_ENABLED, which changes the layout of classes such as
// ondemand::document_stream. Every file of the module must agree on it.
#include <pyconfig.h>

// As in src/fastsimdjson.cpp: Pyodide's pyconfig.h defines _REENTRANT, but
// without pthreads a stream that starts its stage 1 thread fails, in a
// noexcept function (a crash).
#if defined(__EMSCRIPTEN__) && !defined(__EMSCRIPTEN_PTHREADS__)
#undef _REENTRANT
#endif

#include "simdjson_msgpack.cpp"
