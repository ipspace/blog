#!/bin/bash
#
# Compatibility wrapper: the 'blog' command is implemented in blog-util.py
#
exec "$(dirname "${BASH_SOURCE[0]}")/blog-util.py" "$@"
