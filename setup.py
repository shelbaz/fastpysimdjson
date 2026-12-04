from setuptools import setup, Extension
from setuptools.command.build_ext import build_ext

# SIMDJSON_ENABLE_NAN_INF: accept NaN/Infinity (any case of nan, inf,
# and infinity). Off in the amalgamation unless the build defines it.
DEFINES = [("NDEBUG", None), ("SIMDJSON_ENABLE_NAN_INF", "1"),
           ("SIMDJSON_MSGPACK_EXTERNAL_ZMIJ", "1")]

ext = Extension(
    "fastsimdjson",
    # src/fastsimdjson.cpp includes vendor/simdjson.cpp (a unity build).
    # vendor/simdjson_arrow.cpp (NDJSON to Arrow and back) also holds zmij, which
    # writes the floats of dumps and dumpb (declared in vendor/zmij.h).
    # vendor/simdjson_msgpack.cpp (JSON to MessagePack and back) uses that zmij
    # too (SIMDJSON_MSGPACK_EXTERNAL_ZMIJ). src/arrow_unit.cpp and
    # src/msgpack_unit.cpp compile them with pyconfig.h, as Python.h does for
    # src/fastsimdjson.cpp: simdjson must see the same _REENTRANT in every file.
    sources=["src/fastsimdjson.cpp", "vendor/simdutf.cpp", "src/arrow_unit.cpp",
             "src/msgpack_unit.cpp"],
    depends=["src/typed.h", "vendor/simdjson.cpp", "vendor/simdjson.h", "vendor/simdutf.h",
             "vendor/zmij.h", "vendor/simdjson_arrow.cpp", "vendor/simdjson_arrow.h",
             "vendor/simdjson_msgpack.cpp", "vendor/simdjson_msgpack.h"],
    include_dirs=["vendor"],
    language="c++",
    define_macros=DEFINES,
)


class BuildExt(build_ext):
    def build_extensions(self):
        msvc = self.compiler.compiler_type == "msvc"
        args = ["/std:c++17", "/O2", "/EHsc", "/utf-8"] if msvc else ["-std=c++17", "-O3"]
        for e in self.extensions:
            e.extra_compile_args = args
        super().build_extensions()


# src/fastsimdjson-stubs: the type information (PEP 561), a stub-only package
# that type checkers read and Python never imports. (With package_dir, an
# in-place build still puts the extension in src/.)
setup(ext_modules=[ext], cmdclass={"build_ext": BuildExt},
      packages=["fastsimdjson-stubs"], package_dir={"": "src"},
      package_data={"fastsimdjson-stubs": ["__init__.pyi"]})
