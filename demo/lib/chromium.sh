#!/bin/zsh
# macOS gives the browser's own texts, such as the button of a file field, in the language of the computer.
exec $DEMO_CHROMIUM "$@" -AppleLanguages "($DEMO_LANGUAGE)"
