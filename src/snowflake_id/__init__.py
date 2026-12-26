# Copyright (C) 2021-2026 by Vd.
# This file is part of Snowflake package.
# Snowflake is released under the MIT License (see LICENSE-MIT) or Apache 2.0 (see LICENSE-APACHE) at your option.


from importlib import metadata

from .snowflake import MAX_INSTANCE, MAX_SEQ, MAX_TS, Snowflake, SnowflakeGenerator

__all__ = ('MAX_INSTANCE', 'MAX_SEQ', 'MAX_TS', 'VERSION', 'Snowflake', 'SnowflakeGenerator', '__version__', 'version')

try:
    VERSION = metadata.version(__name__)
except metadata.PackageNotFoundError:
    VERSION = "0+unknown"

__version__ = VERSION


def version():
    return VERSION
