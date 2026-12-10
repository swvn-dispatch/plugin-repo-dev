"""One uncalled, suppressed official finding."""

import tempfile


def suppressed_temporary_filename():
    # codeql[py/insecure-temporary-file]
    return tempfile.mktemp()
